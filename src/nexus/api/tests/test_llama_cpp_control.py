# pyright: reportMissingParameterType=false, reportUnknownParameterType=false, reportUnknownArgumentType=false, reportUnknownMemberType=false, reportAttributeAccessIssue=false, reportPrivateUsage=false, reportUnknownLambdaType=false
import subprocess
from pathlib import Path

import pytest

from nexus.api import main as api_main
from nexus.api.main import API
from nexus.shared.types.common import Host
from nexus.shared.types.state import State


class FakeRpcManager:
    def __init__(self, endpoint: Host | None = None, error: str | None = None) -> None:
        self.endpoint = endpoint
        self.error = error
        self.cache_enabled = True
        self.stopped = False

    @property
    def running(self) -> bool:
        return self.endpoint is not None and not self.stopped

    def ensure_running(self) -> Host | None:
        return self.endpoint

    def stop(self) -> None:
        self.stopped = True
        self.endpoint = None


def _api(manager: FakeRpcManager | None = None) -> API:
    api = object.__new__(API)
    api.state = State()
    api._llama_rpc = manager or FakeRpcManager()
    return api


def test_llama_cpp_status_reports_binaries(monkeypatch) -> None:
    monkeypatch.setattr(api_main, "llama_server_binary", lambda: "/usr/bin/llama-server")
    monkeypatch.setattr(api_main, "llama_cli_binary", lambda: "/usr/bin/llama-cli")
    monkeypatch.setattr(api_main, "llama_rpc_server_binary", lambda: "/usr/bin/rpc-server")
    monkeypatch.setattr(api_main.shutil, "which", lambda name: f"/usr/bin/{name}")

    api = _api(FakeRpcManager(endpoint=Host(ip="10.0.0.2", port=50052)))
    status = api.get_llama_cpp_status()

    assert status.llama_server_path == "/usr/bin/llama-server"
    assert status.rpc_server_path == "/usr/bin/rpc-server"
    assert status.rpc_running is True
    assert status.rpc_endpoint == "10.0.0.2:50052"
    assert status.apt_available is True


@pytest.mark.asyncio
async def test_install_llama_cpp_rejects_unsupported_package_manager(monkeypatch) -> None:
    monkeypatch.setattr(api_main.shutil, "which", lambda _name: None)

    response = await _api().install_llama_cpp()

    assert response.ok is False
    assert "Unsupported package manager" in response.message


@pytest.mark.asyncio
async def test_install_llama_cpp_runs_noninteractive_sudo(monkeypatch) -> None:
    calls: list[list[str]] = []

    def fake_which(name: str) -> str | None:
        return f"/usr/bin/{name}" if name in {"apt-get", "sudo"} else None

    def fake_run(command: list[str], **_kwargs) -> subprocess.CompletedProcess[str]:
        calls.append(command)
        return subprocess.CompletedProcess(command, 0, "installed", "")

    monkeypatch.setattr(api_main.shutil, "which", fake_which)
    monkeypatch.setattr(api_main.subprocess, "run", fake_run)

    response = await _api().install_llama_cpp()

    assert response.ok is True
    assert calls == [["sudo", "-n", "apt-get", "install", "-y", "llama.cpp"]]
    assert response.stdout == "installed"


@pytest.mark.asyncio
async def test_install_llama_cpp_rpc_builds_and_installs_binary(
    monkeypatch, tmp_path: Path
) -> None:
    calls: list[list[str]] = []
    source_dir = tmp_path / "llama_cpp" / "source"
    build_dir = tmp_path / "llama_cpp" / "build"
    bin_dir = tmp_path / "bin"
    rpc_binary = bin_dir / "rpc-server"

    def fake_which(name: str) -> str | None:
        return f"/usr/bin/{name}" if name in {"apt-get", "sudo", "git", "cmake"} else None

    def fake_run(command: list[str], **_kwargs) -> subprocess.CompletedProcess[str]:
        calls.append(command)
        if command[:3] == ["git", "clone", "--depth"]:
            source_dir.mkdir(parents=True)
        if command[:2] == ["cmake", "--build"]:
            built = build_dir / "bin" / "rpc-server"
            built.parent.mkdir(parents=True)
            built.write_bytes(b"rpc")
        return subprocess.CompletedProcess(command, 0, "ok\n", "")

    monkeypatch.setattr(api_main.shutil, "which", fake_which)
    monkeypatch.setattr(api_main.subprocess, "run", fake_run)
    monkeypatch.setattr(api_main, "NEXUS_CACHE_HOME", tmp_path)
    monkeypatch.setattr(api_main, "NEXUS_LLAMA_CPP_BIN_DIR", bin_dir)
    monkeypatch.setattr(api_main, "NEXUS_LLAMA_CPP_RPC_SERVER", rpc_binary)
    monkeypatch.setattr(api_main.os, "cpu_count", lambda: 1)

    response = await _api().install_llama_cpp_rpc()

    assert response.ok is True
    assert rpc_binary.read_bytes() == b"rpc"
    assert ["cmake", "--build", str(build_dir), "--target", "rpc-server", "-j1"] in calls


@pytest.mark.asyncio
async def test_install_llama_cpp_rpc_reports_missing_tools(monkeypatch) -> None:
    monkeypatch.setattr(api_main.shutil, "which", lambda name: None)

    response = await _api().install_llama_cpp_rpc()

    assert response.ok is False
    assert "Missing required install tools" in response.message
    assert "--target rpc-server" in response.manual_command


@pytest.mark.asyncio
async def test_start_and_stop_llama_cpp_rpc() -> None:
    manager = FakeRpcManager(endpoint=Host(ip="10.0.0.2", port=50052))
    api = _api(manager)

    start_response = await api.start_llama_cpp_rpc()
    stop_response = await api.stop_llama_cpp_rpc()

    assert start_response.ok is True
    assert start_response.status is not None
    assert start_response.status.rpc_endpoint == "10.0.0.2:50052"
    assert stop_response.ok is True
    assert manager.stopped is True
