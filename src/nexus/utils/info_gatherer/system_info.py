import socket

import psutil

from nexus.shared.types.profiling import NetworkInterfaceInfo
from nexus.utils.platform.linux import (
    linux_cpu_name,
    linux_distribution_name,
    linux_kernel_version,
    linux_model_name,
)


def get_os_version() -> str:
    """Return the Linux distribution string for this node."""
    return linux_distribution_name()


async def get_os_build_version() -> str:
    """Return the Linux kernel version string."""
    return linux_kernel_version()


async def get_friendly_name() -> str:
    """Return the Linux hostname used as the user-facing node name."""
    return socket.gethostname()


async def get_network_interfaces() -> list[NetworkInterfaceInfo]:
    interfaces_info: list[NetworkInterfaceInfo] = []

    for iface, services in psutil.net_if_addrs().items():
        for service in services:
            match service.family:
                case socket.AF_INET | socket.AF_INET6:
                    interfaces_info.append(
                        NetworkInterfaceInfo(
                            name=iface,
                            ip_address=service.address,
                            interface_type="unknown",
                        )
                    )
                case _:
                    pass

    return interfaces_info


async def get_model_and_chip() -> tuple[str, str]:
    """Get platform model and chip/CPU information."""
    return (linux_model_name(), linux_cpu_name())
