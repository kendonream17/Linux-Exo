import os
import tomllib
from collections.abc import Sequence
from dataclasses import dataclass, field
from typing import Self

import anyio
from anyio import fail_after, to_thread
from loguru import logger
from pydantic import ValidationError

from nexus.shared.constants import NEXUS_CONFIG_FILE, NEXUS_DEFAULT_MODELS_DIR
from nexus.shared.types.common import BackendName, Host
from nexus.shared.types.memory import Memory
from nexus.shared.types.profiling import (
    DiskUsage,
    MemoryUsage,
    NetworkInterfaceInfo,
    NodeCapabilities,
)
from nexus.utils.channels import Sender
from nexus.utils.llama_cpp import (
    LlamaCppRpcServerManager,
    llama_cpp_available,
    llama_rpc_server_binary,
    llama_server_binary,
)
from nexus.utils.platform.linux import linux_nvidia_gpu_available
from nexus.utils.pydantic_ext import TaggedModel
from nexus.utils.task_group import TaskGroup

from .system_info import (
    get_friendly_name,
    get_model_and_chip,
    get_network_interfaces,
    get_os_build_version,
    get_os_version,
)


class StaticNodeInformation(TaggedModel):
    """Node information that should NEVER change, to be gathered once at startup"""

    model: str
    chip: str
    os_version: str
    os_build_version: str

    @classmethod
    async def gather(cls) -> Self:
        model, chip = await get_model_and_chip()
        return cls(
            model=model,
            chip=chip,
            os_version=get_os_version(),
            os_build_version=await get_os_build_version(),
        )


class NodeNetworkInterfaces(TaggedModel):
    ifaces: Sequence[NetworkInterfaceInfo]


class NodeConfig(TaggedModel):
    """Node configuration from NEXUS_CONFIG_FILE, reloaded from the file only at startup. Other changes should come in through the API and propagate from there"""

    @classmethod
    async def gather(cls) -> Self | None:
        cfg_file = anyio.Path(NEXUS_CONFIG_FILE)
        await cfg_file.parent.mkdir(parents=True, exist_ok=True)
        await cfg_file.touch(exist_ok=True)
        async with await cfg_file.open("rb") as f:
            try:
                contents = (await f.read()).decode("utf-8")
                data = tomllib.loads(contents)
                return cls.model_validate(data)
            except (tomllib.TOMLDecodeError, UnicodeDecodeError, ValidationError):
                logger.warning("Invalid config file, skipping...")
                return None


class MiscData(TaggedModel):
    """Node information that may slowly change that doesn't fall into the other categories"""

    friendly_name: str

    @classmethod
    async def gather(cls) -> Self:
        return cls(friendly_name=await get_friendly_name())


class NodeDiskUsage(TaggedModel):
    """Disk space information for the models directory."""

    disk_usage: DiskUsage

    @classmethod
    async def gather(cls) -> Self:
        return cls(
            disk_usage=await to_thread.run_sync(
                DiskUsage.from_path, NEXUS_DEFAULT_MODELS_DIR
            )
        )


class PlatformCapabilities(TaggedModel):
    capabilities: NodeCapabilities

    @classmethod
    async def gather(
        cls,
        *,
        llama_rpc_endpoint: Host | None = None,
        llama_rpc_cache_enabled: bool = False,
    ) -> Self:
        nvidia_gpu = await to_thread.run_sync(linux_nvidia_gpu_available)
        has_llama_server = llama_server_binary() is not None
        has_llama_rpc_server = llama_rpc_server_binary() is not None
        has_llama_cpp = llama_cpp_available()
        backends: list[BackendName] = [BackendName.Mlx]
        if has_llama_cpp or has_llama_rpc_server:
            backends.append(BackendName.LlamaCpp)
        if nvidia_gpu:
            backends.append(BackendName.GpuDistributed)
        return cls(
            capabilities=NodeCapabilities(
                platform="linux",
                cpu_inference=True,
                socket_distributed=True,
                rdma=False,
                gpu_acceleration=nvidia_gpu,
                backend_availability=tuple(backends),
                llama_cpp_available=has_llama_cpp,
                llama_server_available=has_llama_server,
                llama_rpc_server_available=has_llama_rpc_server,
                llama_rpc_endpoint=llama_rpc_endpoint,
                llama_rpc_cache_enabled=llama_rpc_cache_enabled,
                compute_tier=3 if nvidia_gpu else 1,
                interconnect_tier=2 if nvidia_gpu else 1,
                expected_tps_class=3 if nvidia_gpu else 1,
                notes=(
                    "Ubuntu/Linux CPU inference is supported.",
                    "NVIDIA CUDA device detected."
                    if nvidia_gpu
                    else "No NVIDIA CUDA device detected.",
                    "llama.cpp runtime detected."
                    if has_llama_cpp
                    else "llama.cpp runtime not detected.",
                    "llama.cpp rpc-server endpoint active."
                    if llama_rpc_endpoint is not None
                    else "llama.cpp rpc-server endpoint not active.",
                    "Linux RDMA/JACCL placement is disabled until explicitly implemented.",
                ),
            )
        )


GatheredInfo = (
    MemoryUsage
    | NodeNetworkInterfaces
    | NodeConfig
    | MiscData
    | StaticNodeInformation
    | NodeDiskUsage
    | PlatformCapabilities
)


@dataclass
class InfoGatherer:
    info_sender: Sender[GatheredInfo]
    _tg: TaskGroup = field(init=False, default_factory=TaskGroup)
    _psutil_enabled: bool = field(init=False, default=False)
    _llama_rpc: LlamaCppRpcServerManager = field(
        init=False, default_factory=LlamaCppRpcServerManager
    )

    async def run(self):
        async with self._tg as tg:
            tg.start_soon(self._monitor_memory_usage, 1)
            tg.start_soon(self._watch_system_info, 10)
            tg.start_soon(self._monitor_misc, 60)
            tg.start_soon(self._monitor_static_info, 60)
            tg.start_soon(self._monitor_disk_usage, 30)
            tg.start_soon(self._monitor_platform_capabilities, 60)

            nc = await NodeConfig.gather()
            if nc is not None:
                await self.info_sender.send(nc)

    def shutdown(self):
        self._tg.cancel_tasks()
        self._llama_rpc.stop()

    async def _monitor_static_info(self, static_info_poll_interval: float):
        while True:
            try:
                with fail_after(30):
                    await self.info_sender.send(await StaticNodeInformation.gather())
            except Exception as e:
                logger.opt(exception=e).warning("Error gathering static node info")
            await anyio.sleep(static_info_poll_interval)

    async def _monitor_misc(self, misc_poll_interval: float):
        while True:
            try:
                with fail_after(10):
                    await self.info_sender.send(await MiscData.gather())
            except Exception as e:
                logger.opt(exception=e).warning("Error gathering misc data")
            await anyio.sleep(misc_poll_interval)

    async def _monitor_memory_usage(self, memory_poll_rate: float):
        if self._psutil_enabled:
            return
        self._psutil_enabled = True
        override_memory_env = os.getenv("OVERRIDE_MEMORY_MB")
        override_memory: int | None = (
            Memory.from_mb(int(override_memory_env)).in_bytes
            if override_memory_env
            else None
        )
        while True:
            try:
                await self.info_sender.send(
                    MemoryUsage.from_psutil(override_memory=override_memory)
                )
            except Exception as e:
                logger.opt(exception=e).warning("Error gathering memory usage")
            await anyio.sleep(memory_poll_rate)

    async def _watch_system_info(self, interface_watcher_interval: float):
        while True:
            try:
                with fail_after(10):
                    nics = await get_network_interfaces()
                    await self.info_sender.send(NodeNetworkInterfaces(ifaces=nics))
            except Exception as e:
                logger.opt(exception=e).warning("Error gathering network interfaces")
            await anyio.sleep(interface_watcher_interval)

    async def _monitor_disk_usage(self, disk_poll_interval: float):
        while True:
            try:
                with fail_after(5):
                    await self.info_sender.send(await NodeDiskUsage.gather())
            except Exception as e:
                logger.opt(exception=e).warning("Error gathering disk usage")
            await anyio.sleep(disk_poll_interval)

    async def _monitor_platform_capabilities(self, poll_interval: float):
        while True:
            try:
                with fail_after(5):
                    endpoint = await to_thread.run_sync(self._llama_rpc.ensure_running)
                    await self.info_sender.send(
                        await PlatformCapabilities.gather(
                            llama_rpc_endpoint=endpoint,
                            llama_rpc_cache_enabled=self._llama_rpc.cache_enabled,
                        )
                    )
            except Exception as e:
                logger.opt(exception=e).warning("Error gathering platform capabilities")
            await anyio.sleep(poll_interval)
