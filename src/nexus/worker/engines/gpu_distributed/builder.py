from collections import deque
from collections.abc import Generator, Iterable
from dataclasses import dataclass, field
from typing import BinaryIO

from nexus.shared.types.chunks import Chunk, ErrorChunk
from nexus.shared.types.common import ModelId
from nexus.shared.types.tasks import GenerationTask, TaskId
from nexus.shared.types.worker.instances import BoundInstance
from nexus.shared.types.worker.runner_response import (
    CancelledResponse,
    FinishedResponse,
    ModelLoadingResponse,
)
from nexus.worker.disaggregated.server import PrefillRequest
from nexus.worker.engines.base import Builder, Engine

_UNSUPPORTED_MESSAGE = (
    "gpu_distributed backend placement is available only as a capability-guarded "
    "selection target in this build. The production GPU-distributed execution "
    "adapter is not implemented yet; select mlx for MLX CPU/CUDA execution."
)


@dataclass
class GpuDistributedBuilder(Builder):
    model_id: ModelId

    def connect(self, bound_instance: BoundInstance) -> None:
        pass

    def load(self, bound_instance: BoundInstance) -> Generator[ModelLoadingResponse]:
        yield ModelLoadingResponse(layers_loaded=1, total=1)

    def build(self) -> Engine:
        return GpuDistributedEngine(model_id=self.model_id)

    def close(self) -> None:
        pass


@dataclass
class GpuDistributedEngine(Engine):
    model_id: ModelId
    queue: deque[GenerationTask] = field(default_factory=deque, init=False)
    _cancelled_tasks: set[TaskId] = field(default_factory=set, init=False)

    def warmup(self) -> None:
        pass

    def submit(self, task: GenerationTask) -> None:
        self.queue.append(task)

    def step(
        self,
    ) -> Iterable[tuple[TaskId, Chunk | CancelledResponse | FinishedResponse]]:
        if not self.queue:
            return ()
        task = self.queue.popleft()
        if self.should_cancel(task.task_id):
            return ((task.task_id, CancelledResponse()),)
        return (
            (
                task.task_id,
                ErrorChunk(model=self.model_id, error_message=_UNSUPPORTED_MESSAGE),
            ),
            (task.task_id, FinishedResponse()),
        )

    def close(self) -> None:
        self.queue.clear()

    def serve_prefill(self, request: PrefillRequest, wfile: BinaryIO) -> None:
        raise NotImplementedError("gpu_distributed backend does not support prefill")
