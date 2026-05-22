from collections.abc import Mapping
from copy import deepcopy
from typing import Sequence

from nexus.master.placement_utils import (
    Cycle,
    filter_cycles_by_memory,
    get_mlx_jaccl_coordinators,
    get_mlx_jaccl_devices_matrix,
    get_mlx_ring_hosts_by_node,
    get_shard_assignments,
    get_smallest_cycles,
)
from nexus.shared.models.model_cards import ModelId
from nexus.shared.topology import Topology
from nexus.shared.types.commands import (
    CancelDownload,
    CreateInstance,
    DeleteInstance,
    DownloadCommand,
    PlaceInstance,
)
from nexus.shared.types.common import BackendName, NodeId, PlacementPolicy
from nexus.shared.types.events import (
    Event,
    InstanceCreated,
    InstanceDeleted,
    TaskStatusUpdated,
)
from nexus.shared.types.memory import Memory
from nexus.shared.types.profiling import (
    MemoryUsage,
    NodeCapabilities,
    NodeNetworkInfo,
)
from nexus.shared.types.tasks import Task, TaskId, TaskStatus
from nexus.shared.types.worker.downloads import (
    DownloadCompleted,
    DownloadFailed,
    DownloadOngoing,
    DownloadPending,
    DownloadProgress,
)
from nexus.shared.types.worker.instances import (
    Instance,
    InstanceId,
    InstanceMeta,
    LlamaCppRpcInstance,
    MlxJacclInstance,
    MlxRingInstance,
)
from nexus.shared.types.worker.runners import RunnerId, ShardAssignments
from nexus.shared.types.worker.shards import PipelineShardMetadata, Sharding
from nexus.utils.ports import random_ephemeral_port


def add_instance_to_placements(
    command: CreateInstance,
    topology: Topology,
    current_instances: Mapping[InstanceId, Instance],
) -> Mapping[InstanceId, Instance]:
    # TODO: validate against topology

    return {**current_instances, command.instance.instance_id: command.instance}


def _get_node_download_fraction(
    node_id: NodeId,
    model_id: ModelId,
    download_status: Mapping[NodeId, Sequence[DownloadProgress]],
) -> float:
    """Return the download fraction (0.0–1.0) for a model on a given node."""
    for progress in download_status.get(node_id, []):
        if progress.shard_metadata.model_card.model_id != model_id:
            continue
        match progress:
            case DownloadCompleted():
                return 1.0
            case DownloadOngoing():
                total = progress.download_progress.total.in_bytes
                return (
                    progress.download_progress.downloaded.in_bytes / total
                    if total > 0
                    else 0.0
                )
            case DownloadPending():
                total = progress.total.in_bytes
                return progress.downloaded.in_bytes / total if total > 0 else 0.0
            case DownloadFailed():
                return 0.0
    return 0.0


def _cycle_download_score(
    cycle: Cycle,
    model_id: ModelId,
    download_status: Mapping[NodeId, Sequence[DownloadProgress]],
) -> float:
    """Sum of download fractions across all nodes in a cycle."""
    return sum(
        _get_node_download_fraction(node_id, model_id, download_status)
        for node_id in cycle
    )


def place_instance(
    command: PlaceInstance,
    topology: Topology,
    current_instances: Mapping[InstanceId, Instance],
    node_memory: Mapping[NodeId, MemoryUsage],
    node_network: Mapping[NodeId, NodeNetworkInfo],
    required_nodes: set[NodeId] | None = None,
    download_status: Mapping[NodeId, Sequence[DownloadProgress]] | None = None,
    node_capabilities: Mapping[NodeId, NodeCapabilities] | None = None,
) -> dict[InstanceId, Instance]:
    unknown_caps = NodeCapabilities(
        platform="unknown",
        cpu_inference=False,
        socket_distributed=False,
        rdma=False,
        gpu_acceleration=False,
    )

    def _llama_cpp_coordinator(cycle: Cycle) -> NodeId | None:
        if node_capabilities is None:
            return cycle.node_ids[0] if len(cycle.node_ids) == 1 else None
        candidates = [
            node_id
            for node_id in cycle.node_ids
            if node_capabilities.get(node_id, unknown_caps).llama_server_available
        ]
        if not candidates:
            return None
        return max(
            candidates,
            key=lambda node_id: (
                node_memory[node_id].ram_available,
                str(node_id),
            ),
        )

    def _cycle_has_llama_cpp(cycle: Cycle) -> bool:
        coordinator = _llama_cpp_coordinator(cycle)
        if coordinator is None:
            return False
        if len(cycle.node_ids) == 1:
            return True
        if node_capabilities is None:
            return False
        for node_id in cycle.node_ids:
            if node_id == coordinator:
                continue
            caps = node_capabilities.get(node_id, unknown_caps)
            if not caps.llama_rpc_server_available or caps.llama_rpc_endpoint is None:
                return False
        return True

    def _cycle_has_backend(cycle: Cycle, backend: BackendName) -> bool:
        if backend == BackendName.LlamaCpp:
            return _cycle_has_llama_cpp(cycle)
        if node_capabilities is None:
            return backend == BackendName.Mlx
        return all(
            backend in node_capabilities.get(node_id, unknown_caps).backend_availability
            for node_id in cycle.node_ids
        )

    def _policy_order() -> tuple[BackendName, ...]:
        if command.placement_policy == PlacementPolicy.Performance:
            return (BackendName.GpuDistributed, BackendName.LlamaCpp, BackendName.Mlx)
        if command.placement_policy == PlacementPolicy.Compatibility:
            return (BackendName.Mlx, BackendName.LlamaCpp, BackendName.GpuDistributed)
        return (BackendName.GpuDistributed, BackendName.Mlx, BackendName.LlamaCpp)

    def _backend_candidates() -> tuple[BackendName, ...]:
        policy_order = _policy_order()
        if command.backend_preference is None:
            return policy_order
        if command.backend_preference == BackendName.GpuDistributed:
            return (
                BackendName.GpuDistributed,
                BackendName.LlamaCpp,
                BackendName.Mlx,
            )
        return (
            command.backend_preference,
            *(backend for backend in policy_order if backend != command.backend_preference),
        )

    def _choose_backend_for_cycle(cycle: Cycle) -> BackendName:
        for backend in _backend_candidates():
            if _cycle_has_backend(cycle, backend):
                return backend
        return BackendName.Mlx

    def _backend_rank_for_cycle(cycle: Cycle) -> int:
        backend = _choose_backend_for_cycle(cycle)
        return len(_backend_candidates()) - _backend_candidates().index(backend)

    cycles = topology.get_cycles()
    candidate_cycles = list(filter(lambda it: len(it) >= command.min_nodes, cycles))

    # Filter to cycles containing all required nodes (subset matching)
    if required_nodes:
        candidate_cycles = [
            cycle
            for cycle in candidate_cycles
            if required_nodes.issubset(cycle.node_ids)
        ]
    cycles_with_sufficient_memory = filter_cycles_by_memory(
        candidate_cycles, node_memory, command.model_card.storage_size
    )
    if len(cycles_with_sufficient_memory) == 0:
        raise ValueError("No cycles found with sufficient memory")

    if command.sharding == Sharding.Tensor:
        if not command.model_card.supports_tensor:
            raise ValueError(
                f"Requested Tensor sharding but this model does not support tensor parallelism: {command.model_card.model_id}"
            )
        # TODO: the condition here for tensor parallel is not correct, but it works good enough for now.
        # DeepSeek V4 is MQA (num_key_value_heads=1) but its sharding strategy
        # head-parallelises wq_b/wo_a and shards MoE experts instead of splitting
        # KV heads, so the kv-head divisibility check doesn't apply.
        is_deepseek_v4 = command.model_card.base_model.startswith("DeepSeek V4")
        kv_heads = command.model_card.num_key_value_heads
        cycles_with_sufficient_memory = [
            cycle
            for cycle in cycles_with_sufficient_memory
            if command.model_card.hidden_size % len(cycle) == 0
            and (is_deepseek_v4 or kv_heads is None or kv_heads % len(cycle) == 0)
        ]
        if not cycles_with_sufficient_memory:
            raise ValueError(
                f"No tensor sharding found for model with "
                f"hidden_size={command.model_card.hidden_size}"
                f"{f', num_key_value_heads={kv_heads}' if kv_heads is not None else ''}"
                f" across candidate cycles"
            )
    if command.sharding == Sharding.Pipeline and command.model_card.model_id == ModelId(
        "mlx-community/DeepSeek-V3.1-8bit"
    ):
        raise ValueError(
            "Pipeline parallelism is not supported for DeepSeek V3.1 (8-bit)"
        )
    if (
        command.sharding == Sharding.Pipeline
        and command.model_card.base_model.startswith("Gemma 4")
    ):
        cycles_with_sufficient_memory = [
            cycle for cycle in cycles_with_sufficient_memory if len(cycle) == 1
        ]
        if not cycles_with_sufficient_memory:
            raise ValueError(
                "Pipeline parallelism is not supported for Gemma 4; use tensor parallelism instead."
            )

    smallest_cycles = get_smallest_cycles(cycles_with_sufficient_memory)

    if command.instance_meta == InstanceMeta.MlxJaccl:
        raise ValueError("MLX/JACCL RDMA placement is disabled in the Linux-only fork")

    cycles_with_leaf_nodes: list[Cycle] = [
        cycle
        for cycle in smallest_cycles
        if any(topology.node_is_leaf(node_id) for node_id in cycle)
    ]

    resolved_download_status = download_status or {}
    candidate_cycles = (
        cycles_with_leaf_nodes if cycles_with_leaf_nodes != [] else smallest_cycles
    )

    if command.backend_preference == BackendName.LlamaCpp:
        llama_cycles = [
            cycle
            for cycle in candidate_cycles
            if _cycle_has_backend(cycle, BackendName.LlamaCpp)
        ]
        if not llama_cycles:
            raise ValueError(
                "Requested llama_cpp backend, but no candidate placement has a "
                "llama-server coordinator and usable rpc-server endpoints. Install "
                "llama-server on at least one selected node and rpc-server on peers, "
                "or use a single node that can run llama-server."
            )
        candidate_cycles = llama_cycles

    selected_cycle = max(
        candidate_cycles,
        key=lambda cycle: (
            _backend_rank_for_cycle(cycle),
            _cycle_download_score(
                cycle, command.model_card.model_id, resolved_download_status
            ),
            sum(
                (node_memory[node_id].ram_available for node_id in cycle),
                start=Memory(),
            ),
            tuple(str(node_id) for node_id in cycle.node_ids),
        ),
    )

    # Single-node: force Pipeline/Ring (Tensor and Jaccl require multi-node)
    if len(selected_cycle) == 1:
        command = command.model_copy(
            update={
                "instance_meta": InstanceMeta.MlxRing,
                "sharding": Sharding.Pipeline,
            }
        )

    cycle_digraph: Topology = topology.get_subgraph_from_nodes(selected_cycle.node_ids)

    instance_id = InstanceId()
    target_instances = dict(deepcopy(current_instances))
    selected_backend = _choose_backend_for_cycle(selected_cycle)

    if selected_backend == BackendName.LlamaCpp:
        coordinator_node_id = _llama_cpp_coordinator(selected_cycle)
        if coordinator_node_id is None:
            raise ValueError("No llama.cpp coordinator node with llama-server found")
        coordinator_runner_id = RunnerId()
        coordinator_shard = PipelineShardMetadata(
            model_card=command.model_card,
            device_rank=0,
            world_size=1,
            start_layer=0,
            end_layer=command.model_card.n_layers,
            n_layers=command.model_card.n_layers,
        )
        coordinator_assignments = ShardAssignments(
            model_id=command.model_card.model_id,
            runner_to_shard={coordinator_runner_id: coordinator_shard},
            node_to_runner={coordinator_node_id: coordinator_runner_id},
        )
        rpc_endpoints = {}
        if node_capabilities is not None:
            rpc_endpoints = {
                node_id: caps.llama_rpc_endpoint
                for node_id in selected_cycle.node_ids
                if node_id != coordinator_node_id
                for caps in [node_capabilities.get(node_id, unknown_caps)]
                if caps.llama_rpc_endpoint is not None
            }
        target_instances[instance_id] = LlamaCppRpcInstance(
            instance_id=instance_id,
            shard_assignments=coordinator_assignments,
            backend=BackendName.LlamaCpp,
            placement_policy=command.placement_policy,
            coordinator_node_id=coordinator_node_id,
            rpc_endpoints=rpc_endpoints,
            llama_server_port=random_ephemeral_port(),
        )
        return target_instances

    shard_assignments = get_shard_assignments(
        command.model_card, selected_cycle, command.sharding, node_memory
    )

    match command.instance_meta:
        case InstanceMeta.MlxJaccl:
            # TODO(evan): shard assignments should contain information about ranks, this is ugly
            def get_device_rank(node_id: NodeId) -> int:
                runner_id = shard_assignments.node_to_runner[node_id]
                shard_metadata = shard_assignments.runner_to_shard.get(runner_id)
                assert shard_metadata is not None
                return shard_metadata.device_rank

            zero_node_ids = [
                node_id
                for node_id in selected_cycle.node_ids
                if get_device_rank(node_id) == 0
            ]
            assert len(zero_node_ids) == 1
            coordinator_node_id = zero_node_ids[0]

            mlx_jaccl_devices = get_mlx_jaccl_devices_matrix(
                [node_id for node_id in selected_cycle],
                cycle_digraph,
            )
            mlx_jaccl_coordinators = get_mlx_jaccl_coordinators(
                coordinator=coordinator_node_id,
                coordinator_port=random_ephemeral_port(),
                cycle_digraph=cycle_digraph,
                node_network=node_network,
            )
            target_instances[instance_id] = MlxJacclInstance(
                instance_id=instance_id,
                shard_assignments=shard_assignments,
                jaccl_devices=mlx_jaccl_devices,
                jaccl_coordinators=mlx_jaccl_coordinators,
            )
        case InstanceMeta.MlxRing:
            ephemeral_port = random_ephemeral_port()
            hosts_by_node = get_mlx_ring_hosts_by_node(
                selected_cycle=selected_cycle,
                cycle_digraph=cycle_digraph,
                ephemeral_port=ephemeral_port,
                node_network=node_network,
            )
            target_instances[instance_id] = MlxRingInstance(
                instance_id=instance_id,
                shard_assignments=shard_assignments,
                hosts_by_node=hosts_by_node,
                ephemeral_port=ephemeral_port,
                backend=selected_backend,
                placement_policy=command.placement_policy,
            )

    return target_instances


def delete_instance(
    command: DeleteInstance,
    current_instances: Mapping[InstanceId, Instance],
) -> dict[InstanceId, Instance]:
    target_instances = dict(deepcopy(current_instances))
    if command.instance_id in target_instances:
        del target_instances[command.instance_id]
        return target_instances
    raise ValueError(f"Instance {command.instance_id} not found")


def get_transition_events(
    current_instances: Mapping[InstanceId, Instance],
    target_instances: Mapping[InstanceId, Instance],
    tasks: Mapping[TaskId, Task],
) -> Sequence[Event]:
    events: list[Event] = []

    # find instances to create
    for instance_id, instance in target_instances.items():
        if instance_id not in current_instances:
            events.append(
                InstanceCreated(
                    instance=instance,
                )
            )

    # find instances to delete
    for instance_id in current_instances:
        if instance_id not in target_instances:
            for task in tasks.values():
                if task.instance_id == instance_id and task.task_status in [
                    TaskStatus.Pending,
                    TaskStatus.Running,
                ]:
                    events.append(
                        TaskStatusUpdated(
                            task_status=TaskStatus.Cancelled,
                            task_id=task.task_id,
                        )
                    )

            events.append(
                InstanceDeleted(
                    instance_id=instance_id,
                )
            )

    return events


def cancel_unnecessary_downloads(
    instances: Mapping[InstanceId, Instance],
    download_status: Mapping[NodeId, Sequence[DownloadProgress]],
) -> Sequence[DownloadCommand]:
    commands: list[DownloadCommand] = []
    currently_downloading = [
        (k, v.shard_metadata.model_card.model_id)
        for k, vs in download_status.items()
        for v in vs
        if isinstance(v, (DownloadOngoing))
    ]
    active_models = set(
        (
            node_id,
            instance.shard_assignments.runner_to_shard[runner_id].model_card.model_id,
        )
        for instance in instances.values()
        for node_id, runner_id in instance.shard_assignments.node_to_runner.items()
    )
    for pair in currently_downloading:
        if pair not in active_models:
            commands.append(CancelDownload(target_node_id=pair[0], model_id=pair[1]))

    return commands
