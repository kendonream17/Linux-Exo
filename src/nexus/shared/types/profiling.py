import shutil
from collections.abc import Sequence
from pathlib import Path
from typing import Literal, Self

import psutil

from nexus.shared.types.common import BackendName, Host
from nexus.shared.types.memory import Memory
from nexus.utils.pydantic_ext import FrozenModel


class MemoryUsage(FrozenModel):
    ram_total: Memory
    ram_available: Memory
    swap_total: Memory
    swap_available: Memory

    @classmethod
    def from_bytes(
        cls, *, ram_total: int, ram_available: int, swap_total: int, swap_available: int
    ) -> Self:
        return cls(
            ram_total=Memory.from_bytes(ram_total),
            ram_available=Memory.from_bytes(ram_available),
            swap_total=Memory.from_bytes(swap_total),
            swap_available=Memory.from_bytes(swap_available),
        )

    @classmethod
    def from_psutil(cls, *, override_memory: int | None) -> Self:
        vm = psutil.virtual_memory()
        sm = psutil.swap_memory()

        return cls.from_bytes(
            ram_total=vm.total,
            ram_available=vm.available if override_memory is None else override_memory,
            swap_total=sm.total,
            swap_available=sm.free,
        )


class DiskUsage(FrozenModel):
    """Disk space usage for the models directory."""

    total: Memory
    available: Memory

    @classmethod
    def from_path(cls, path: Path) -> Self:
        """Get disk usage stats for the partition containing path."""
        total, _used, free = shutil.disk_usage(path)
        return cls(
            total=Memory.from_bytes(total),
            available=Memory.from_bytes(free),
        )


class SystemPerformanceProfile(FrozenModel):
    # TODO: flops_fp16: float

    gpu_usage: float = 0.0
    temp: float = 0.0
    sys_power: float = 0.0
    pcpu_usage: float = 0.0
    ecpu_usage: float = 0.0


InterfaceType = Literal["wifi", "ethernet", "maybe_ethernet", "unknown"]


class NetworkInterfaceInfo(FrozenModel):
    name: str
    ip_address: str
    interface_type: InterfaceType = "unknown"


class NodeIdentity(FrozenModel):
    """Static and slow-changing node identification data."""

    model_id: str = "Unknown"
    chip_id: str = "Unknown"
    friendly_name: str = "Unknown"
    os_version: str = "Unknown"
    os_build_version: str = "Unknown"


class NodeNetworkInfo(FrozenModel):
    """Network interface information for a node."""

    interfaces: Sequence[NetworkInterfaceInfo] = []


PlatformName = Literal["linux", "unknown"]


class NodeCapabilities(FrozenModel):
    """Runtime capabilities advertised by each node.

    The Linux-first fork treats these as the source of truth for user-facing
    support status. RDMA and GPU acceleration are explicit capabilities rather
    than implied by model names or platform-specific UI branches.
    """

    platform: PlatformName
    cpu_inference: bool
    socket_distributed: bool
    rdma: bool
    gpu_acceleration: bool
    backend_availability: tuple[BackendName, ...] = (BackendName.Mlx,)
    llama_cpp_available: bool = False
    llama_server_available: bool = False
    llama_rpc_server_available: bool = False
    llama_rpc_endpoint: Host | None = None
    llama_rpc_cache_enabled: bool = False
    compute_tier: int = 1
    interconnect_tier: int = 1
    expected_tps_class: int = 1
    notes: tuple[str, ...] = ()
