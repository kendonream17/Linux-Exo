import resource

import loguru

from nexus.shared.types.common import BackendName
from nexus.shared.types.events import Event, RunnerStatusUpdated
from nexus.shared.types.tasks import Task, TaskId
from nexus.shared.types.worker.instances import BoundInstance
from nexus.shared.types.worker.runners import RunnerFailed
from nexus.utils.channels import ClosedResourceError, MpReceiver, MpSender
from nexus.worker.engines.base import Builder

logger: "loguru.Logger" = loguru.logger


def entrypoint(
    bound_instance: BoundInstance,
    event_sender: MpSender[Event],
    task_receiver: MpReceiver[Task],
    cancel_receiver: MpReceiver[TaskId],
    _logger: "loguru.Logger",
) -> None:
    global logger
    logger = _logger

    soft, hard = resource.getrlimit(resource.RLIMIT_NOFILE)
    resource.setrlimit(resource.RLIMIT_NOFILE, (min(max(soft, 2048), hard), hard))

    # Import main after setting global logger - this lets us just import logger from this module
    try:
        from nexus.worker.runner.runner import Runner

        builder: Builder

        backend = bound_instance.instance.backend

        if bound_instance.is_image_model:
            if backend != BackendName.Mlx:
                raise ValueError(
                    f"Image models currently require backend={BackendName.Mlx.value}; "
                    f"got backend={backend.value}"
                )
            from nexus.worker.engines.image.builder import MfluxBuilder

            builder = MfluxBuilder(
                event_sender, cancel_receiver, bound_instance.bound_shard
            )
        elif backend == BackendName.Mlx:
            from nexus.worker.engines.mlx.patches import apply_mlx_patches

            apply_mlx_patches()

            from nexus.worker.engines.mlx.builder import MlxBuilder

            # evil sharing of the event sender
            builder = MlxBuilder(
                model_id=bound_instance.bound_shard.model_card.model_id,
                event_sender=event_sender,
                cancel_receiver=cancel_receiver,
            )
        elif backend == BackendName.LlamaCpp:
            from nexus.worker.engines.llama_cpp.builder import LlamaCppBuilder

            builder = LlamaCppBuilder(
                model_id=bound_instance.bound_shard.model_card.model_id
            )
        elif backend == BackendName.GpuDistributed:
            from nexus.worker.engines.gpu_distributed.builder import (
                GpuDistributedBuilder,
            )

            builder = GpuDistributedBuilder(
                model_id=bound_instance.bound_shard.model_card.model_id
            )
        else:
            raise ValueError(f"Unsupported runner backend: {backend}")

        runner = Runner(bound_instance, builder, event_sender, task_receiver)
        runner.main()

    except ClosedResourceError:
        logger.warning("Runner communication closed unexpectedly")
    except Exception as e:
        logger.opt(exception=e).warning(
            f"Runner {bound_instance.bound_runner_id} crashed with critical exception {e}"
        )
        event_sender.send(
            RunnerStatusUpdated(
                runner_id=bound_instance.bound_runner_id,
                runner_status=RunnerFailed(error_message=str(e)),
            )
        )
    finally:
        try:
            event_sender.close()
            task_receiver.close()
        finally:
            event_sender.join()
            task_receiver.join()
            logger.info("bye from the runner")
