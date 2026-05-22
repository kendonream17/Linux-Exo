import os
import platform as py_platform
import sys

from loguru import logger

from nexus.shared.constants import (
    DASHBOARD_DIR,
    NEXUS_CACHE_HOME,
    NEXUS_CONFIG_HOME,
    NEXUS_DATA_HOME,
    NEXUS_DEFAULT_MODELS_DIR,
)
from nexus.utils.platform.linux import (
    ensure_linux_mlx_gpp14_shim,
    linux_cpu_name,
    linux_default_gpp_major,
    linux_distribution_name,
    linux_mlx_recommended_cxx,
)


def log_platform_preflight() -> None:
    logger.info(f"Platform: {sys.platform} ({py_platform.machine()})")
    logger.info(f"Python: {sys.version.split()[0]}")
    logger.info(f"Config dir: {NEXUS_CONFIG_HOME}")
    logger.info(f"Data dir: {NEXUS_DATA_HOME}")
    logger.info(f"Cache dir: {NEXUS_CACHE_HOME}")
    logger.info(f"Models dir: {NEXUS_DEFAULT_MODELS_DIR}")

    if sys.platform == "linux":
        logger.info(f"Linux distribution: {linux_distribution_name()}")
        logger.info(f"CPU: {linux_cpu_name()}")
        logger.info("Linux milestone: CPU inference path enabled")
        logger.info("Linux milestone: CUDA, Vulkan, and RDMA are disabled by default")
        gpp_major = linux_default_gpp_major()
        if gpp_major is not None:
            logger.info(f"Detected g++ major version: {gpp_major}")
        if os.environ.get("CXX") is None and gpp_major is not None and gpp_major >= 15:
            recommended_cxx = linux_mlx_recommended_cxx()
            if recommended_cxx is not None:
                os.environ["CXX"] = recommended_cxx
                logger.warning(
                    "Detected g++ >= 15. Setting CXX={} for MLX CPU JIT compatibility.",
                    recommended_cxx,
                )
            else:
                logger.warning(
                    "Detected g++ >= 15 with no g++-14 available. MLX CPU warmup may fail; "
                    "install g++-14 and run with CXX=g++-14."
                )
        shim_dir = ensure_linux_mlx_gpp14_shim()
        if shim_dir is not None:
            logger.warning(
                "Installed Linux MLX compiler shim at {} so g++ resolves to g++-14.",
                shim_dir,
            )

    if DASHBOARD_DIR is None:
        logger.warning(
            "Dashboard assets not found. Build them with: "
            "cd dashboard && npm install && npm run build"
        )
    else:
        logger.info(f"Dashboard dir: {DASHBOARD_DIR}")
