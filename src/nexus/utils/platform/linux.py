import os
import platform as py_platform
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

import psutil


def read_os_release(path: Path | None = None) -> dict[str, str]:
    os_release_path = path or Path("/etc/os-release")
    if not os_release_path.exists():
        return {}

    values: dict[str, str] = {}
    for raw_line in os_release_path.read_text(
        encoding="utf-8", errors="replace"
    ).splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        values[key] = value.strip().strip('"')
    return values


def linux_distribution_name() -> str:
    values = read_os_release()
    return values.get("PRETTY_NAME") or values.get("NAME") or "Linux"


def linux_cpu_name() -> str:
    cpu_name = py_platform.processor()
    if cpu_name:
        return cpu_name

    cpu_info = Path("/proc/cpuinfo")
    if cpu_info.exists():
        for line in cpu_info.read_text(encoding="utf-8", errors="replace").splitlines():
            if line.lower().startswith("model name"):
                _, value = line.split(":", 1)
                value = value.strip()
                if value:
                    return value

    return py_platform.machine() or "Unknown CPU"


def linux_model_name() -> str:
    distribution = linux_distribution_name()
    machine = py_platform.machine()
    return f"{distribution} ({machine})" if machine else distribution


def linux_kernel_version() -> str:
    return py_platform.release() or "Unknown"


def linux_gpu_detected() -> bool:
    return any(
        candidate.exists()
        for candidate in (
            Path("/proc/driver/nvidia/version"),
            Path("/dev/nvidia0"),
        )
    ) or shutil.which("nvidia-smi") is not None


def linux_nvidia_gpu_available() -> bool:
    if Path("/dev/nvidia0").exists() or Path("/proc/driver/nvidia/version").exists():
        return True

    nvidia_smi = shutil.which("nvidia-smi")
    if nvidia_smi is None:
        return False

    try:
        result = subprocess.run(
            [nvidia_smi, "-L"],
            check=False,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=2,
        )
    except (OSError, subprocess.TimeoutExpired):
        return False

    return result.returncode == 0


def linux_cpu_inference_available() -> bool:
    return psutil.virtual_memory().total > 0


def linux_default_gpp_major() -> int | None:
    gpp = shutil.which("g++")
    if gpp is None:
        return None
    try:
        result = subprocess.run(
            [gpp, "--version"],
            check=False,
            capture_output=True,
            text=True,
            timeout=2,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None
    if result.returncode != 0:
        return None
    first_line = (result.stdout or "").splitlines()
    if not first_line:
        return None
    match = re.search(r"\b(\d+)\.\d+(\.\d+)?\b", first_line[0])
    if not match:
        return None
    return int(match.group(1))


def linux_mlx_recommended_cxx() -> str | None:
    if shutil.which("g++-14") is not None:
        return "g++-14"
    return None


def linux_cxx_major(cxx: str) -> int | None:
    try:
        result = subprocess.run(
            [cxx, "--version"],
            check=False,
            capture_output=True,
            text=True,
            timeout=2,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None
    if result.returncode != 0:
        return None
    first_line = (result.stdout or "").splitlines()
    if not first_line:
        return None
    match = re.search(r"\b(\d+)\.\d+(\.\d+)?\b", first_line[0])
    if not match:
        return None
    return int(match.group(1))


def ensure_linux_mlx_gpp14_shim() -> str | None:
    """Prepend a PATH shim that maps `g++` -> `g++-14` for MLX JIT.

    Returns the shim directory when installed, otherwise None.
    """
    gpp14 = shutil.which("g++-14")
    if gpp14 is None:
        return None

    current_gpp_major = linux_default_gpp_major()
    if current_gpp_major is None or current_gpp_major < 15:
        return None

    existing_path = os.environ.get("PATH", "")
    for segment in existing_path.split(":"):
        if segment.endswith("/nexus-linux-shims") and Path(segment, "g++").exists():
            return segment

    shim_dir = Path(tempfile.gettempdir()) / "nexus-linux-shims"
    shim_dir.mkdir(parents=True, exist_ok=True)
    shim = shim_dir / "g++"
    shim.write_text(
        f"#!/usr/bin/env bash\nexec {gpp14} -fpermissive \"$@\"\n", encoding="utf-8"
    )
    shim.chmod(0o755)

    os.environ["PATH"] = f"{shim_dir}:{existing_path}" if existing_path else str(shim_dir)
    return str(shim_dir)
