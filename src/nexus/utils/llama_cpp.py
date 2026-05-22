import os
import shlex
import shutil
import socket
import subprocess
import time
from pathlib import Path

import psutil
from loguru import logger

from nexus.shared.constants import NEXUS_MODELS_DIRS, NEXUS_MODELS_READ_ONLY_DIRS
from nexus.shared.types.common import Host, ModelId


def llama_server_binary() -> str | None:
    return shutil.which("llama-server")


def llama_cli_binary() -> str | None:
    return shutil.which("llama-cli")


def llama_rpc_server_binary() -> str | None:
    return shutil.which("rpc-server")


def llama_cpp_available() -> bool:
    return llama_server_binary() is not None or llama_cli_binary() is not None


def find_gguf_model(model_id: ModelId) -> Path | None:
    normalized = model_id.normalize()
    for models_dir in (*NEXUS_MODELS_DIRS, *NEXUS_MODELS_READ_ONLY_DIRS):
        model_dir = models_dir / normalized
        if not model_dir.exists():
            continue
        if gguf := next(iter(sorted(model_dir.rglob("*.gguf"))), None):
            return gguf
    return None


def first_lan_ipv4() -> str | None:
    for _iface, services in psutil.net_if_addrs().items():
        for service in services:
            if service.family != socket.AF_INET:
                continue
            address = service.address
            if address.startswith("127."):
                continue
            return address
    return None


def llama_rpc_bind_host() -> str:
    return os.getenv("NEXUS_LLAMA_CPP_BIND_HOST", "0.0.0.0")


def llama_rpc_advertise_host() -> str | None:
    return os.getenv("NEXUS_LLAMA_CPP_ADVERTISE_HOST") or first_lan_ipv4()


def llama_rpc_port() -> int:
    return int(os.getenv("NEXUS_LLAMA_CPP_RPC_PORT", "50052"))


def llama_rpc_cache_enabled() -> bool:
    return os.getenv("NEXUS_LLAMA_CPP_CACHE", "true").lower() == "true"


def split_extra_args(env_var: str) -> list[str]:
    return shlex.split(os.getenv(env_var, ""))


class LlamaCppRpcServerManager:
    def __init__(self) -> None:
        self._process: subprocess.Popen[str] | None = None
        self.endpoint: Host | None = None
        self.cache_enabled: bool = llama_rpc_cache_enabled()
        self.error: str | None = None

    @property
    def running(self) -> bool:
        return self._process is not None and self._process.poll() is None

    def ensure_running(self) -> Host | None:
        binary = llama_rpc_server_binary()
        if binary is None:
            self.error = "rpc-server not found in PATH"
            return None

        advertise_host = llama_rpc_advertise_host()
        if advertise_host is None:
            self.error = (
                "Unable to determine a LAN address for llama.cpp RPC advertisement; "
                "set NEXUS_LLAMA_CPP_ADVERTISE_HOST"
            )
            return None

        endpoint = Host(ip=advertise_host, port=llama_rpc_port())
        self.endpoint = endpoint

        if self.running:
            return endpoint

        cmd = [
            binary,
            "--host",
            llama_rpc_bind_host(),
            "-p",
            str(endpoint.port),
        ]
        if self.cache_enabled:
            cmd.append("-c")
        cmd.extend(split_extra_args("NEXUS_LLAMA_CPP_RPC_EXTRA_ARGS"))

        logger.info(f"Starting llama.cpp rpc-server: {' '.join(cmd)}")
        try:
            self._process = subprocess.Popen(
                cmd,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                text=True,
            )
        except Exception as exc:
            self.error = f"Failed to start rpc-server: {exc}"
            logger.warning(self.error)
            return None

        time.sleep(0.2)
        if not self.running:
            rc = None if self._process is None else self._process.poll()
            self.error = f"rpc-server exited during startup with code {rc}"
            logger.warning(self.error)
            return None

        self.error = None
        return endpoint

    def stop(self) -> None:
        process = self._process
        self._process = None
        if process is None or process.poll() is not None:
            return
        process.terminate()
        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait(timeout=5)
