import contextlib
import os
import shutil
import subprocess
from collections import deque
from collections.abc import Generator, Iterable
from dataclasses import dataclass, field
from pathlib import Path
from typing import BinaryIO

from exo.shared.constants import EXO_MODELS_DIRS, EXO_MODELS_READ_ONLY_DIRS
from exo.shared.types.chunks import Chunk, ErrorChunk, TokenChunk
from exo.shared.types.common import ModelId
from exo.shared.types.tasks import GenerationTask, TaskId, TextGeneration
from exo.shared.types.worker.instances import BoundInstance
from exo.shared.types.worker.runner_response import (
    CancelledResponse,
    FinishedResponse,
    ModelLoadingResponse,
)
from exo.worker.disaggregated.server import PrefillRequest
from exo.worker.engines.base import Builder, Engine


def _find_llama_cli() -> str | None:
    return shutil.which("llama-cli")


def _find_gguf_model(model_id: ModelId) -> Path | None:
    normalized = model_id.normalize()
    for models_dir in (*EXO_MODELS_DIRS, *EXO_MODELS_READ_ONLY_DIRS):
        model_dir = models_dir / normalized
        if not model_dir.exists():
            continue
        if gguf := next(iter(sorted(model_dir.rglob("*.gguf"))), None):
            return gguf
    return None


def _prompt_from_task(task: TextGeneration) -> str:
    params = task.task_params
    parts: list[str] = []
    if params.instructions:
        parts.append(f"system: {params.instructions}")
    for message in params.input:
        parts.append(f"{message.role}: {message.content}")
    parts.append("assistant:")
    return "\n".join(parts)


@dataclass
class LlamaCppBuilder(Builder):
    model_id: ModelId
    llama_cli: str | None = None
    gguf_model: Path | None = None
    unsupported_reason: str | None = None

    def connect(self, bound_instance: BoundInstance) -> None:
        shard = bound_instance.bound_shard
        if shard.world_size != 1:
            self.unsupported_reason = (
                "llama_cpp backend currently supports only single-node instances; "
                f"got world_size={shard.world_size}"
            )

    def load(self, bound_instance: BoundInstance) -> Generator[ModelLoadingResponse]:
        self.llama_cli = _find_llama_cli()
        self.gguf_model = _find_gguf_model(self.model_id)
        if self.llama_cli is None:
            self.unsupported_reason = "llama_cpp backend requires llama-cli in PATH"
        elif self.gguf_model is None:
            self.unsupported_reason = (
                "llama_cpp backend requires a local .gguf model file under "
                "EXO_MODELS_DIRS or EXO_MODELS_READ_ONLY_DIRS"
            )
        yield ModelLoadingResponse(layers_loaded=1, total=1)

    def build(self) -> Engine:
        return LlamaCppEngine(
            model_id=self.model_id,
            llama_cli=self.llama_cli,
            gguf_model=self.gguf_model,
            unsupported_reason=self.unsupported_reason,
        )

    def close(self) -> None:
        pass


@dataclass
class LlamaCppEngine(Engine):
    model_id: ModelId
    llama_cli: str | None
    gguf_model: Path | None
    unsupported_reason: str | None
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

        if self.unsupported_reason is not None:
            return (
                (
                    task.task_id,
                    ErrorChunk(
                        model=self.model_id,
                        error_message=self.unsupported_reason,
                    ),
                ),
                (task.task_id, FinishedResponse()),
            )

        assert self.llama_cli is not None
        assert self.gguf_model is not None
        timeout = int(os.getenv("EXO_LLAMA_CPP_TIMEOUT_S", "300"))
        max_tokens = task.task_params.max_output_tokens or 128
        cmd = [
            self.llama_cli,
            "-m",
            str(self.gguf_model),
            "-p",
            _prompt_from_task(task),
            "-n",
            str(max_tokens),
        ]
        if task.task_params.temperature is not None:
            cmd.extend(["--temp", str(task.task_params.temperature)])
        if task.task_params.top_p is not None:
            cmd.extend(["--top-p", str(task.task_params.top_p)])

        try:
            result = subprocess.run(
                cmd,
                check=False,
                capture_output=True,
                text=True,
                timeout=timeout,
            )
        except Exception as exc:
            return (
                (
                    task.task_id,
                    ErrorChunk(
                        model=self.model_id,
                        error_message=f"llama_cpp execution failed: {exc}",
                    ),
                ),
                (task.task_id, FinishedResponse()),
            )

        if result.returncode != 0:
            stderr = result.stderr.strip() or result.stdout.strip()
            return (
                (
                    task.task_id,
                    ErrorChunk(
                        model=self.model_id,
                        error_message=(
                            f"llama_cpp exited with code {result.returncode}: {stderr}"
                        ),
                    ),
                ),
                (task.task_id, FinishedResponse()),
            )

        return (
            (
                task.task_id,
                TokenChunk(
                    model=self.model_id,
                    text=result.stdout,
                    token_id=0,
                    usage=None,
                    finish_reason="stop",
                ),
            ),
            (task.task_id, FinishedResponse()),
        )

    def close(self) -> None:
        with contextlib.suppress(AttributeError):
            self.queue.clear()

    def serve_prefill(self, request: PrefillRequest, wfile: BinaryIO) -> None:
        raise NotImplementedError("llama_cpp backend does not support remote prefill")
