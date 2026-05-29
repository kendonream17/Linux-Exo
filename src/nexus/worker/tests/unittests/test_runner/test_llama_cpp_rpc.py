# pyright: reportPrivateUsage=false, reportMissingParameterType=false, reportUnknownParameterType=false, reportUnknownMemberType=false
from pathlib import Path

from nexus.shared.types.chunks import TokenChunk
from nexus.shared.types.common import CommandId, ModelId
from nexus.shared.types.tasks import TaskId, TextGeneration
from nexus.shared.types.text_generation import InputMessage, InputMessageContent
from nexus.shared.types.worker.instances import InstanceId
from nexus.shared.types.worker.runner_response import FinishedResponse
from nexus.worker.engines.llama_cpp import builder
from nexus.worker.engines.llama_cpp.builder import (
    LlamaCppEngine,
    LlamaCppRpcRuntime,
    _request_from_task,
)


def _task() -> TextGeneration:
    from nexus.shared.types.text_generation import TextGenerationTaskParams

    return TextGeneration(
        task_id=TaskId("task"),
        instance_id=InstanceId("instance"),
        command_id=CommandId("command"),
        task_params=TextGenerationTaskParams(
            model=ModelId("local/model"),
            input=[
                InputMessage(
                    role="user",
                    content=InputMessageContent("hello"),
                )
            ],
            max_output_tokens=12,
            temperature=0.2,
        ),
    )


def test_llama_rpc_runtime_builds_server_command(monkeypatch, tmp_path: Path) -> None:
    model_dir = tmp_path / "local--model"
    model_dir.mkdir()
    gguf = model_dir / "model.gguf"
    gguf.write_bytes(b"gguf")
    monkeypatch.setattr(builder, "llama_server_binary", lambda: "/bin/llama-server")
    monkeypatch.setattr("nexus.utils.llama_cpp.NEXUS_MODELS_DIRS", (tmp_path,))
    monkeypatch.setattr("nexus.utils.llama_cpp.NEXUS_MODELS_READ_ONLY_DIRS", ())

    runtime = LlamaCppRpcRuntime(
        model_id=ModelId("local/model"),
        server_port=61234,
        rpc_addresses=["10.0.0.2:50052", "10.0.0.3:50052"],
        extra_args=["--ctx-size", "4096"],
    )
    runtime.prepare()

    assert runtime.command() == [
        "/bin/llama-server",
        "-m",
        str(gguf),
        "--host",
        "127.0.0.1",
        "--port",
        "61234",
        "--rpc",
        "10.0.0.2:50052,10.0.0.3:50052",
        "--ctx-size",
        "4096",
    ]


def test_llama_request_uses_openai_chat_payload() -> None:
    body = _request_from_task(_task())

    assert body["model"] == "local/model"
    assert body["messages"] == [{"role": "user", "content": "hello"}]
    assert body["stream"] is True
    assert body["max_tokens"] == 12
    assert body["temperature"] == 0.2


def test_llama_engine_maps_streaming_chunks(monkeypatch) -> None:
    class FakeStream:
        def __enter__(self):
            return self

        def __exit__(self, *args):
            return None

        def raise_for_status(self) -> None:
            pass

        def iter_lines(self):
            yield 'data: {"choices":[{"delta":{"content":"hel"},"finish_reason":null}]}'
            yield 'data: {"choices":[{"delta":{"content":"lo"},"finish_reason":null}]}'
            yield 'data: {"choices":[{"delta":{},"finish_reason":"stop"}]}'
            yield "data: [DONE]"

    class FakeClient:
        def __init__(self, *args, **kwargs):
            pass

        def __enter__(self):
            return self

        def __exit__(self, *args):
            return None

        def stream(self, *args, **kwargs):
            return FakeStream()

    monkeypatch.setattr(builder.httpx, "Client", FakeClient)
    runtime = LlamaCppRpcRuntime(
        model_id=ModelId("local/model"),
        server_port=61234,
        rpc_addresses=[],
    )
    engine = LlamaCppEngine(runtime=runtime)

    results = list(engine._run_chat(_task()))

    chunks = [result for _, result in results]
    assert [chunk.text for chunk in chunks if isinstance(chunk, TokenChunk)] == [
        "hel",
        "lo",
        "",
    ]
    assert [chunk.finish_reason for chunk in chunks if isinstance(chunk, TokenChunk)][
        -1
    ] == "stop"
    assert isinstance(chunks[-1], FinishedResponse)
