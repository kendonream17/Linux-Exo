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
