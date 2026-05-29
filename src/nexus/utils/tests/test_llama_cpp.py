# pyright: reportMissingParameterType=false, reportUnknownParameterType=false, reportUnknownArgumentType=false, reportUnknownMemberType=false, reportUnknownLambdaType=false
from pathlib import Path

from nexus.utils import llama_cpp


class FakeProcess:
    def __init__(self, cmd, **kwargs):
        self.cmd = cmd
        self.terminated = False
        self.killed = False

    def poll(self):
        return None

    def terminate(self):
        self.terminated = True

    def kill(self):
        self.killed = True

    def wait(self, timeout=None):
        return 0


def test_rpc_server_manager_starts_and_stops(monkeypatch) -> None:
    created: list[FakeProcess] = []

    def fake_popen(cmd, **kwargs):
        process = FakeProcess(cmd, **kwargs)
        created.append(process)
        return process

    monkeypatch.setattr(llama_cpp, "llama_rpc_server_binary", lambda: "/bin/rpc-server")
    monkeypatch.setattr(llama_cpp, "llama_rpc_advertise_host", lambda: "10.0.0.2")
    monkeypatch.setattr(llama_cpp.subprocess, "Popen", fake_popen)
    monkeypatch.setattr(llama_cpp.time, "sleep", lambda _: None)

    manager = llama_cpp.LlamaCppRpcServerManager()
    endpoint = manager.ensure_running()

    assert endpoint is not None
    assert endpoint.ip == "10.0.0.2"
    assert endpoint.port == 50052
    assert created[0].cmd == [
        "/bin/rpc-server",
        "--host",
        "0.0.0.0",
        "-p",
        "50052",
        "-c",
    ]

    manager.stop()
    assert created[0].terminated is True


def test_rpc_server_binary_falls_back_to_nexus_build_output(
    monkeypatch, tmp_path: Path
) -> None:
    built_binary = tmp_path / "build" / "bin" / "rpc-server"
    built_binary.parent.mkdir(parents=True)
    built_binary.write_text("")

    monkeypatch.delenv("NEXUS_LLAMA_CPP_RPC_SERVER", raising=False)
    monkeypatch.setattr(llama_cpp.shutil, "which", lambda _name: None)
    monkeypatch.setattr(llama_cpp, "NEXUS_LLAMA_CPP_RPC_SERVER", tmp_path / "bin" / "rpc-server")
    monkeypatch.setattr(llama_cpp, "NEXUS_LLAMA_CPP_BUILD_RPC_SERVER", built_binary)

    assert llama_cpp.llama_rpc_server_binary() == str(built_binary)
