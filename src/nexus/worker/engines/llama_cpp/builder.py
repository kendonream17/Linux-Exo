import json
import os
import subprocess
import time
from collections import deque
from collections.abc import Generator, Iterable, Mapping
from dataclasses import dataclass, field
from typing import Any, BinaryIO, Literal, cast

import httpx

from nexus.shared.types.chunks import Chunk, ErrorChunk, TokenChunk
from nexus.shared.types.common import ModelId
from nexus.shared.types.tasks import GenerationTask, TaskId, TextGeneration
from nexus.shared.types.text_generation import TextGenerationTaskParams
from nexus.shared.types.worker.instances import BoundInstance, LlamaCppRpcInstance
from nexus.shared.types.worker.runner_response import (
    CancelledResponse,
    FinishedResponse,
    ModelLoadingResponse,
)
from nexus.utils.llama_cpp import (
    find_gguf_model,
    llama_server_binary,
    split_extra_args,
)
from nexus.worker.disaggregated.server import PrefillRequest
from nexus.worker.engines.base import Builder, Engine
from nexus.worker.runner.bootstrap import logger


def _messages_from_params(params: TextGenerationTaskParams) -> list[dict[str, str]]:
    messages: list[dict[str, str]] = []
    if params.instructions:
        messages.append({"role": "system", "content": str(params.instructions)})
    for message in params.input:
        role = message.role
        if role not in ("system", "user", "assistant", "tool"):
            role = "user"
        messages.append({"role": role, "content": str(message.content)})
    return messages


def _request_from_task(task: TextGeneration) -> dict[str, Any]:
    params = task.task_params
    body: dict[str, Any] = {
        "model": str(params.model),
        "messages": _messages_from_params(params),
        "stream": True,
    }
    if params.max_output_tokens is not None:
        body["max_tokens"] = params.max_output_tokens
    if params.temperature is not None:
        body["temperature"] = params.temperature
    if params.top_p is not None:
        body["top_p"] = params.top_p
    if params.stop is not None:
        body["stop"] = params.stop
    return body


def _finish_reason(reason: str | None) -> Literal["stop", "length", "content_filter"]:
    return "length" if reason == "length" else "stop"


@dataclass
class LlamaCppRpcRuntime:
    model_id: ModelId
    server_port: int
    rpc_addresses: list[str]
    extra_args: list[str] = field(default_factory=list)
    server_binary: str | None = None
    model_path: str | None = None
    process: subprocess.Popen[str] | None = None
    startup_error: str | None = None

    @property
    def base_url(self) -> str:
        return f"http://127.0.0.1:{self.server_port}"

    def prepare(self) -> None:
        self.server_binary = llama_server_binary()
        gguf = find_gguf_model(self.model_id)
        self.model_path = str(gguf) if gguf is not None else None
        if self.server_binary is None:
            self.startup_error = "llama_cpp backend requires llama-server in PATH"
        elif self.model_path is None:
            self.startup_error = (
                "llama_cpp backend requires a local .gguf model file under "
                "NEXUS_MODELS_DIRS or NEXUS_MODELS_READ_ONLY_DIRS"
            )

    def command(self) -> list[str]:
        if self.server_binary is None or self.model_path is None:
            return []
        cmd = [
            self.server_binary,
            "-m",
            self.model_path,
            "--host",
            "127.0.0.1",
            "--port",
            str(self.server_port),
        ]
        if self.rpc_addresses:
            cmd.extend(["--rpc", ",".join(self.rpc_addresses)])
        cmd.extend(self.extra_args)
        cmd.extend(split_extra_args("NEXUS_LLAMA_CPP_SERVER_EXTRA_ARGS"))
        return cmd

    def start(self) -> None:
        self.prepare()
        if self.startup_error is not None:
            return
        cmd = self.command()
        logger.info(f"Starting llama-server: {' '.join(cmd)}")
        try:
            self.process = subprocess.Popen(
                cmd,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                text=True,
            )
        except Exception as exc:
            self.startup_error = f"Failed to start llama-server: {exc}"
            return

        timeout = float(os.getenv("NEXUS_LLAMA_CPP_SERVER_START_TIMEOUT_S", "60"))
        deadline = time.monotonic() + timeout
        with httpx.Client(timeout=1.0) as client:
            while time.monotonic() < deadline:
                if self.process.poll() is not None:
                    self.startup_error = (
                        f"llama-server exited during startup with code "
                        f"{self.process.returncode}"
                    )
                    return
                try:
                    response = client.get(f"{self.base_url}/health")
                    if response.status_code < 500:
                        return
                except httpx.HTTPError:
                    pass
                time.sleep(0.25)
        self.startup_error = f"llama-server did not become ready within {timeout}s"

    def stop(self) -> None:
        process = self.process
        self.process = None
        if process is None or process.poll() is not None:
            return
        process.terminate()
        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait(timeout=5)


@dataclass
class LlamaCppBuilder(Builder):
    model_id: ModelId
    runtime: LlamaCppRpcRuntime | None = None

    def connect(self, bound_instance: BoundInstance) -> None:
        pass

    def load(self, bound_instance: BoundInstance) -> Generator[ModelLoadingResponse]:
        instance = bound_instance.instance
        if not isinstance(instance, LlamaCppRpcInstance):
            self.runtime = LlamaCppRpcRuntime(
                model_id=self.model_id,
                server_port=0,
                rpc_addresses=[],
            )
            self.runtime.startup_error = (
                "llama_cpp backend requires LlamaCppRpcInstance placement metadata"
            )
            yield ModelLoadingResponse(layers_loaded=1, total=1)
            return

        rpc_addresses = [
            f"{host.ip}:{host.port}" for host in instance.rpc_endpoints.values()
        ]
        self.runtime = LlamaCppRpcRuntime(
            model_id=self.model_id,
            server_port=instance.llama_server_port,
            rpc_addresses=rpc_addresses,
            extra_args=instance.llama_server_extra_args,
        )
        self.runtime.start()
        yield ModelLoadingResponse(layers_loaded=1, total=1)

    def build(self) -> Engine:
        assert self.runtime is not None
        return LlamaCppEngine(runtime=self.runtime)

    def close(self) -> None:
        if self.runtime is not None:
            self.runtime.stop()


@dataclass
class LlamaCppEngine(Engine):
    runtime: LlamaCppRpcRuntime
    queue: deque[TextGeneration] = field(default_factory=deque, init=False)
    _cancelled_tasks: set[TaskId] = field(default_factory=set, init=False)

    def warmup(self) -> None:
        pass

    def submit(self, task: GenerationTask) -> None:
        assert isinstance(task, TextGeneration)
        self.queue.append(task)

    def step(
        self,
    ) -> Iterable[tuple[TaskId, Chunk | CancelledResponse | FinishedResponse]]:
        if not self.queue:
            return ()
        task = self.queue.popleft()
        if self.should_cancel(task.task_id):
            return ((task.task_id, CancelledResponse()),)
        if self.runtime.startup_error is not None:
            return (
                (
                    task.task_id,
                    ErrorChunk(
                        model=self.runtime.model_id,
                        error_message=self.runtime.startup_error,
                    ),
                ),
                (task.task_id, FinishedResponse()),
            )
        return tuple(self._run_chat(task))

    def _run_chat(
        self, task: TextGeneration
    ) -> Generator[tuple[TaskId, Chunk | FinishedResponse], None, None]:
        try:
            with httpx.Client(timeout=None) as client, client.stream(
                "POST",
                f"{self.runtime.base_url}/v1/chat/completions",
                json=_request_from_task(task),
            ) as response:
                response.raise_for_status()
                token_id = 0
                for line in response.iter_lines():
                    if self.should_cancel(task.task_id):
                        break
                    if not line.startswith("data: "):
                        continue
                    data = line.removeprefix("data: ").strip()
                    if data == "[DONE]":
                        break
                    payload_obj: object = json.loads(data)  # pyright: ignore[reportAny]
                    payload = (
                        cast(Mapping[str, object], payload_obj)
                        if isinstance(payload_obj, dict)
                        else cast(Mapping[str, object], {})
                    )
                    choices: object = payload.get("choices", ())
                    choice = cast(
                        Mapping[str, object],
                        choices[0] if isinstance(choices, list) and choices else {},
                    )
                    delta = cast(Mapping[str, object], choice.get("delta", {}))
                    content = delta.get("content")
                    text = content if isinstance(content, str) else ""
                    raw_finish_reason = choice.get("finish_reason")
                    finish_reason = (
                        raw_finish_reason
                        if isinstance(raw_finish_reason, str)
                        else None
                    )
                    if text:
                        yield (
                            task.task_id,
                            TokenChunk(
                                model=self.runtime.model_id,
                                text=text,
                                token_id=token_id,
                                usage=None,
                                finish_reason=None,
                            ),
                        )
                        token_id += 1
                    if finish_reason:
                        yield (
                            task.task_id,
                            TokenChunk(
                                model=self.runtime.model_id,
                                text="",
                                token_id=token_id,
                                usage=None,
                                finish_reason=_finish_reason(finish_reason),
                            ),
                        )
                        break
        except Exception as exc:
            yield (
                task.task_id,
                ErrorChunk(
                    model=self.runtime.model_id,
                    error_message=f"llama-server request failed: {exc}",
                ),
            )
        yield (task.task_id, FinishedResponse())

    def close(self) -> None:
        self.runtime.stop()
        self.queue.clear()

    def serve_prefill(self, request: PrefillRequest, wfile: BinaryIO) -> None:
        raise NotImplementedError("llama_cpp backend does not support remote prefill")
