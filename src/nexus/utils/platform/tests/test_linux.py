# pyright: reportUnknownArgumentType=false, reportUnknownLambdaType=false
from pathlib import Path

from pytest import MonkeyPatch

from nexus.utils.platform import linux


def _missing_executable(_cmd: str) -> None:
    return None


def _nvidia_smi_path(_cmd: str) -> str:
    return "/usr/bin/nvidia-smi"


def test_read_os_release_parses_quoted_values(tmp_path: Path):
    os_release = tmp_path / "os-release"
    os_release.write_text(
        'NAME="Ubuntu"\nPRETTY_NAME="Ubuntu 24.04.3 LTS"\n# ignored\n',
        encoding="utf-8",
    )

    values = linux.read_os_release(os_release)

    assert values["NAME"] == "Ubuntu"
    assert values["PRETTY_NAME"] == "Ubuntu 24.04.3 LTS"


def test_linux_nvidia_gpu_available_is_false_without_driver_paths_or_smi(
    monkeypatch: MonkeyPatch,
) -> None:
    class MissingPath:
        def __init__(self, _path: str):
            pass

        def exists(self) -> bool:
            return False

    monkeypatch.setattr(linux, "Path", MissingPath)
    monkeypatch.setattr(linux.shutil, "which", _missing_executable)

    assert linux.linux_nvidia_gpu_available() is False


def test_linux_nvidia_gpu_available_uses_nvidia_smi(
    monkeypatch: MonkeyPatch,
) -> None:
    class MissingPath:
        def __init__(self, _path: str):
            pass

        def exists(self) -> bool:
            return False

    class Result:
        returncode = 0

    calls: list[list[str]] = []

    def fake_run(cmd: list[str], **_kwargs: object) -> Result:
        calls.append(cmd)
        return Result()

    monkeypatch.setattr(linux, "Path", MissingPath)
    monkeypatch.setattr(linux.shutil, "which", _nvidia_smi_path)
    monkeypatch.setattr(linux.subprocess, "run", fake_run)

    assert linux.linux_nvidia_gpu_available() is True
    assert calls == [["/usr/bin/nvidia-smi", "-L"]]


def test_linux_default_gpp_major_parses_version(monkeypatch: MonkeyPatch) -> None:
    class Result:
        returncode = 0
        stdout = "g++ (Ubuntu 15.2.0-4ubuntu4) 15.2.0\nCopyright ..."

    monkeypatch.setattr(linux.shutil, "which", lambda _cmd: "/usr/bin/g++")
    monkeypatch.setattr(linux.subprocess, "run", lambda *_args, **_kwargs: Result())

    assert linux.linux_default_gpp_major() == 15


def test_linux_mlx_recommended_cxx_prefers_gpp14(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.setattr(
        linux.shutil,
        "which",
        lambda cmd: "/usr/bin/g++-14" if cmd == "g++-14" else None,
    )

    assert linux.linux_mlx_recommended_cxx() == "g++-14"


def test_linux_cxx_major_parses_explicit_compiler(monkeypatch: MonkeyPatch) -> None:
    class Result:
        returncode = 0
        stdout = "g++-14 (Ubuntu 14.3.0-1ubuntu1) 14.3.0\nCopyright ..."

    monkeypatch.setattr(linux.subprocess, "run", lambda *_args, **_kwargs: Result())

    assert linux.linux_cxx_major("g++-14") == 14


def test_ensure_linux_mlx_gpp14_shim_installs_when_default_gpp_is_15(
    monkeypatch: MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.setenv("PATH", "/usr/bin")
    monkeypatch.setattr(linux, "linux_default_gpp_major", lambda: 15)
    monkeypatch.setattr(
        linux.shutil, "which", lambda cmd: "/usr/bin/g++-14" if cmd == "g++-14" else None
    )
    monkeypatch.setattr(linux.tempfile, "gettempdir", lambda: str(tmp_path))

    shim_dir = linux.ensure_linux_mlx_gpp14_shim()

    assert shim_dir is not None
    shim = Path(shim_dir) / "g++"
    assert shim.exists()
    assert shim.read_text(encoding="utf-8").startswith("#!/usr/bin/env bash")
