import pytest

from nexus.master.placement import (
    get_transition_events,
    place_instance,
)
from nexus.master.tests.conftest import (
    create_node_memory,
    create_node_network,
    create_socket_connection,
)
from nexus.shared.models.model_cards import ModelCard, ModelId, ModelTask
from nexus.shared.topology import Topology
from nexus.shared.types.commands import PlaceInstance
from nexus.shared.types.common import (
    BackendName,
    CommandId,
    Host,
    NodeId,
    PlacementPolicy,
)
from nexus.shared.types.events import (
    InstanceCreated,
    InstanceDeleted,
    TaskStatusUpdated,
)
from nexus.shared.types.memory import Memory
from nexus.shared.types.profiling import NodeCapabilities
from nexus.shared.types.tasks import TaskId, TaskStatus, TextGeneration
from nexus.shared.types.text_generation import (
    InputMessage,
    InputMessageContent,
    TextGenerationTaskParams,
)
from nexus.shared.types.topology import Connection
from nexus.shared.types.worker.downloads import (
    DownloadCompleted,
    DownloadFailed,
    DownloadOngoing,
    DownloadProgressData,
)
from nexus.shared.types.worker.instances import (
    Instance,
    InstanceId,
    InstanceMeta,
    LlamaCppRpcInstance,
    MlxRingInstance,
)
from nexus.shared.types.worker.runners import ShardAssignments
from nexus.shared.types.worker.shards import PipelineShardMetadata, Sharding


@pytest.fixture
def instance() -> Instance:
    return MlxRingInstance(
        instance_id=InstanceId(),
        shard_assignments=ShardAssignments(
            model_id=ModelId("test-model"), runner_to_shard={}, node_to_runner={}
        ),
        hosts_by_node={},
        ephemeral_port=50000,
    )


@pytest.fixture
def model_card() -> ModelCard:
    return ModelCard(
        model_id=ModelId("test-model"),
        storage_size=Memory.from_kb(1000),
        n_layers=10,
        hidden_size=30,
        supports_tensor=True,
        tasks=[ModelTask.TextGeneration],
    )


def place_instance_command(model_card: ModelCard) -> PlaceInstance:
    return PlaceInstance(
        command_id=CommandId(),
        model_card=model_card,
        sharding=Sharding.Pipeline,
        instance_meta=InstanceMeta.MlxRing,
        min_nodes=1,
    )


def _node_caps(*backends: BackendName, gpu: bool = False) -> NodeCapabilities:
    has_llama = BackendName.LlamaCpp in backends
    return NodeCapabilities(
        platform="linux",
        cpu_inference=True,
        socket_distributed=True,
        rdma=False,
        gpu_acceleration=gpu,
        backend_availability=backends or (BackendName.Mlx,),
        llama_cpp_available=has_llama,
        llama_server_available=has_llama,
        llama_rpc_server_available=has_llama,
        llama_rpc_endpoint=Host(ip="169.254.0.10", port=50052) if has_llama else None,
        compute_tier=3 if gpu else 1,
        interconnect_tier=2 if gpu else 1,
        expected_tps_class=3 if gpu else 1,
    )


@pytest.mark.parametrize(
    "available_memory,total_layers,expected_layers",
    [
        ((500, 500, 1000), 12, (3, 3, 6)),
        ((500, 500, 500), 12, (4, 4, 4)),
        ((312, 468, 1092), 12, (2, 3, 7)),
    ],
)
def test_get_instance_placements_create_instance(
    available_memory: tuple[int, int, int],
    total_layers: int,
    expected_layers: tuple[int, int, int],
    model_card: ModelCard,
):
    # arrange
    model_card = model_card.model_copy(
        update={
            "n_layers": total_layers,
            "storage_size": Memory.from_bytes(
                sum(available_memory)
            ),  # make it exactly fit across all nodes
        }
    )
    topology = Topology()

    cic = place_instance_command(model_card)
    node_id_a = NodeId()
    node_id_b = NodeId()
    node_id_c = NodeId()

    # fully connected (directed) between the 3 nodes
    conn_a_b = Connection(
        source=node_id_a, sink=node_id_b, edge=create_socket_connection(1)
    )
    conn_b_c = Connection(
        source=node_id_b, sink=node_id_c, edge=create_socket_connection(2)
    )
    conn_c_a = Connection(
        source=node_id_c, sink=node_id_a, edge=create_socket_connection(3)
    )
    conn_c_b = Connection(
        source=node_id_c, sink=node_id_b, edge=create_socket_connection(4)
    )
    conn_a_c = Connection(
        source=node_id_a, sink=node_id_c, edge=create_socket_connection(5)
    )
    conn_b_a = Connection(
        source=node_id_b, sink=node_id_a, edge=create_socket_connection(6)
    )

    node_memory = {
        node_id_a: create_node_memory(available_memory[0]),
        node_id_b: create_node_memory(available_memory[1]),
        node_id_c: create_node_memory(available_memory[2]),
    }
    node_network = {
        node_id_a: create_node_network(),
        node_id_b: create_node_network(),
        node_id_c: create_node_network(),
    }
    topology.add_node(node_id_a)
    topology.add_node(node_id_b)
    topology.add_node(node_id_c)
    topology.add_connection(conn_a_b)
    topology.add_connection(conn_b_c)
    topology.add_connection(conn_c_a)
    topology.add_connection(conn_c_b)
    topology.add_connection(conn_a_c)
    topology.add_connection(conn_b_a)

    # act
    placements = place_instance(cic, topology, {}, node_memory, node_network)

    # assert
    assert len(placements) == 1
    instance_id = list(placements.keys())[0]
    instance = placements[instance_id]
    assert instance.shard_assignments.model_id == model_card.model_id

    runner_id_a = instance.shard_assignments.node_to_runner[node_id_a]
    runner_id_b = instance.shard_assignments.node_to_runner[node_id_b]
    runner_id_c = instance.shard_assignments.node_to_runner[node_id_c]

    shard_a = instance.shard_assignments.runner_to_shard[runner_id_a]
    shard_b = instance.shard_assignments.runner_to_shard[runner_id_b]
    shard_c = instance.shard_assignments.runner_to_shard[runner_id_c]

    assert shard_a.end_layer - shard_a.start_layer == expected_layers[0]
    assert shard_b.end_layer - shard_b.start_layer == expected_layers[1]
    assert shard_c.end_layer - shard_c.start_layer == expected_layers[2]

    shards = [shard_a, shard_b, shard_c]
    shards_sorted = sorted(shards, key=lambda s: s.start_layer)
    assert shards_sorted[0].start_layer == 0
    assert shards_sorted[-1].end_layer == total_layers


def test_get_instance_placements_one_node_exact_fit() -> None:
    topology = Topology()
    node_id = NodeId()
    topology.add_node(node_id)
    node_memory = {node_id: create_node_memory(1000 * 1024)}
    node_network = {node_id: create_node_network()}
    cic = place_instance_command(
        ModelCard(
            model_id=ModelId("test-model"),
            storage_size=Memory.from_kb(1000),
            n_layers=10,
            hidden_size=1000,
            supports_tensor=True,
            tasks=[ModelTask.TextGeneration],
        ),
    )
    placements = place_instance(cic, topology, {}, node_memory, node_network)

    assert len(placements) == 1
    instance_id = list(placements.keys())[0]
    instance = placements[instance_id]
    assert instance.shard_assignments.model_id == "test-model"
    assert len(instance.shard_assignments.node_to_runner) == 1
    assert len(instance.shard_assignments.runner_to_shard) == 1
    assert len(instance.shard_assignments.runner_to_shard) == 1


def test_get_instance_placements_one_node_fits_with_extra_memory() -> None:
    topology = Topology()
    node_id = NodeId()
    topology.add_node(node_id)
    node_memory = {node_id: create_node_memory(1001 * 1024)}
    node_network = {node_id: create_node_network()}
    cic = place_instance_command(
        ModelCard(
            model_id=ModelId("test-model"),
            storage_size=Memory.from_kb(1000),
            n_layers=10,
            hidden_size=1000,
            supports_tensor=True,
            tasks=[ModelTask.TextGeneration],
        ),
    )
    placements = place_instance(cic, topology, {}, node_memory, node_network)

    assert len(placements) == 1
    instance_id = list(placements.keys())[0]
    instance = placements[instance_id]
    assert instance.shard_assignments.model_id == "test-model"
    assert len(instance.shard_assignments.node_to_runner) == 1
    assert len(instance.shard_assignments.runner_to_shard) == 1
    assert len(instance.shard_assignments.runner_to_shard) == 1


def test_get_instance_placements_one_node_not_fit() -> None:
    topology = Topology()
    node_id = NodeId()
    topology.add_node(node_id)
    node_memory = {node_id: create_node_memory(1000 * 1024)}
    node_network = {node_id: create_node_network()}
    cic = place_instance_command(
        model_card=ModelCard(
            model_id=ModelId("test-model"),
            storage_size=Memory.from_kb(1001),
            n_layers=10,
            hidden_size=1000,
            supports_tensor=True,
            tasks=[ModelTask.TextGeneration],
        ),
    )

    with pytest.raises(ValueError, match="No cycles found with sufficient memory"):
        place_instance(cic, topology, {}, node_memory, node_network)


def test_get_transition_events_no_change(instance: Instance):
    # arrange
    instance_id = InstanceId()
    current_instances = {instance_id: instance}
    target_instances = {instance_id: instance}

    # act
    events = get_transition_events(current_instances, target_instances, {})

    # assert
    assert len(events) == 0


def test_get_transition_events_create_instance(instance: Instance):
    # arrange
    instance_id = InstanceId()
    current_instances: dict[InstanceId, Instance] = {}
    target_instances: dict[InstanceId, Instance] = {instance_id: instance}

    # act
    events = get_transition_events(current_instances, target_instances, {})

    # assert
    assert len(events) == 1
    assert isinstance(events[0], InstanceCreated)


def test_get_transition_events_delete_instance(instance: Instance):
    # arrange
    instance_id = InstanceId()
    current_instances: dict[InstanceId, Instance] = {instance_id: instance}
    target_instances: dict[InstanceId, Instance] = {}

    # act
    events = get_transition_events(current_instances, target_instances, {})

    # assert
    assert len(events) == 1
    assert isinstance(events[0], InstanceDeleted)
    assert events[0].instance_id == instance_id


def test_placement_selects_leaf_nodes(
    model_card: ModelCard,
):
    # arrange
    topology = Topology()

    model_card = model_card.model_copy(update={"storage_size": Memory.from_bytes(1000)})

    node_id_a = NodeId()
    node_id_b = NodeId()
    node_id_c = NodeId()
    node_id_d = NodeId()

    node_memory = {
        node_id_a: create_node_memory(500),
        node_id_b: create_node_memory(600),
        node_id_c: create_node_memory(600),
        node_id_d: create_node_memory(500),
    }
    node_network = {
        node_id_a: create_node_network(),
        node_id_b: create_node_network(),
        node_id_c: create_node_network(),
        node_id_d: create_node_network(),
    }

    topology.add_node(node_id_a)
    topology.add_node(node_id_b)
    topology.add_node(node_id_c)
    topology.add_node(node_id_d)

    # Daisy chain topology (directed)
    topology.add_connection(
        Connection(source=node_id_a, sink=node_id_b, edge=create_socket_connection(1))
    )
    topology.add_connection(
        Connection(source=node_id_b, sink=node_id_a, edge=create_socket_connection(1))
    )
    topology.add_connection(
        Connection(source=node_id_b, sink=node_id_c, edge=create_socket_connection(1))
    )
    topology.add_connection(
        Connection(source=node_id_c, sink=node_id_b, edge=create_socket_connection(1))
    )
    topology.add_connection(
        Connection(source=node_id_c, sink=node_id_d, edge=create_socket_connection(1))
    )
    topology.add_connection(
        Connection(source=node_id_d, sink=node_id_c, edge=create_socket_connection(1))
    )

    cic = place_instance_command(model_card=model_card)

    # act
    placements = place_instance(cic, topology, {}, node_memory, node_network)

    # assert
    assert len(placements) == 1
    instance = list(placements.values())[0]

    assigned_nodes = set(instance.shard_assignments.node_to_runner.keys())
    assert assigned_nodes == set((node_id_a, node_id_b)) or assigned_nodes == set(
        (
            node_id_c,
            node_id_d,
        )
    )


def test_place_mlx_jaccl_rejects_on_linux_cpu_milestone(
    model_card: ModelCard,
):
    topology = Topology()
    node_a = NodeId()
    node_b = NodeId()
    node_c = NodeId()
    node_network = {
        node_a: create_node_network(),
        node_b: create_node_network(),
        node_c: create_node_network(),
    }
    node_memory = {
        node_a: create_node_memory(500),
        node_b: create_node_memory(500),
        node_c: create_node_memory(500),
    }
    command = PlaceInstance(
        sharding=Sharding.Tensor,
        instance_meta=InstanceMeta.MlxJaccl,
        command_id=CommandId(),
        model_card=model_card.model_copy(
            update={"n_layers": 12, "storage_size": Memory.from_bytes(1500)}
        ),
        min_nodes=3,
    )

    for node_id in (node_a, node_b, node_c):
        topology.add_node(node_id)
    topology.add_connection(
        Connection(source=node_a, sink=node_b, edge=create_socket_connection(1))
    )
    topology.add_connection(
        Connection(source=node_b, sink=node_c, edge=create_socket_connection(2))
    )
    topology.add_connection(
        Connection(source=node_c, sink=node_a, edge=create_socket_connection(3))
    )

    with pytest.raises(ValueError, match="Linux-only fork"):
        place_instance(
            command,
            topology,
            {},
            node_memory,
            node_network,
        )


def test_performance_policy_selects_gpu_distributed_when_available(
    model_card: ModelCard,
) -> None:
    model_card = model_card.model_copy(update={"storage_size": Memory.from_bytes(1000)})
    topology = Topology()
    node_id = NodeId("node-gpu")
    topology.add_node(node_id)
    command = place_instance_command(model_card).model_copy(
        update={"placement_policy": PlacementPolicy.Performance}
    )

    placements = place_instance(
        command,
        topology,
        {},
        {node_id: create_node_memory(10_000)},
        {node_id: create_node_network()},
        node_capabilities={
            node_id: _node_caps(
                BackendName.Mlx,
                BackendName.LlamaCpp,
                BackendName.GpuDistributed,
                gpu=True,
            )
        },
    )

    instance = next(iter(placements.values()))
    assert instance.backend == BackendName.GpuDistributed
    assert instance.placement_policy == PlacementPolicy.Performance


def test_compatibility_policy_prefers_mlx_even_with_other_backends(
    model_card: ModelCard,
) -> None:
    model_card = model_card.model_copy(update={"storage_size": Memory.from_bytes(1000)})
    topology = Topology()
    node_id = NodeId("node-compatible")
    topology.add_node(node_id)
    command = place_instance_command(model_card).model_copy(
        update={"placement_policy": PlacementPolicy.Compatibility}
    )

    placements = place_instance(
        command,
        topology,
        {},
        {node_id: create_node_memory(10_000)},
        {node_id: create_node_network()},
        node_capabilities={
            node_id: _node_caps(
                BackendName.Mlx,
                BackendName.LlamaCpp,
                BackendName.GpuDistributed,
                gpu=True,
            )
        },
    )

    instance = next(iter(placements.values()))
    assert instance.backend == BackendName.Mlx
    assert instance.placement_policy == PlacementPolicy.Compatibility


def test_requested_gpu_degrades_to_llama_cpp_on_single_node(
    model_card: ModelCard,
) -> None:
    model_card = model_card.model_copy(update={"storage_size": Memory.from_bytes(1000)})
    topology = Topology()
    node_id = NodeId("node-llama")
    topology.add_node(node_id)
    command = place_instance_command(model_card).model_copy(
        update={"backend_preference": BackendName.GpuDistributed}
    )

    placements = place_instance(
        command,
        topology,
        {},
        {node_id: create_node_memory(10_000)},
        {node_id: create_node_network()},
        node_capabilities={node_id: _node_caps(BackendName.Mlx, BackendName.LlamaCpp)},
    )

    instance = next(iter(placements.values()))
    assert instance.backend == BackendName.LlamaCpp


def test_llama_cpp_preference_selects_rpc_multi_node_instance(
    model_card: ModelCard,
) -> None:
    model_card = model_card.model_copy(update={"storage_size": Memory.from_bytes(1000)})
    topology = Topology()
    node_a = NodeId("node-a")
    node_b = NodeId("node-b")
    for node_id in (node_a, node_b):
        topology.add_node(node_id)
    topology.add_connection(
        Connection(source=node_a, sink=node_b, edge=create_socket_connection(1))
    )
    topology.add_connection(
        Connection(source=node_b, sink=node_a, edge=create_socket_connection(2))
    )
    command = place_instance_command(model_card).model_copy(
        update={"backend_preference": BackendName.LlamaCpp, "min_nodes": 2}
    )

    placements = place_instance(
        command,
        topology,
        {},
        {node_a: create_node_memory(10_000), node_b: create_node_memory(10_000)},
        {node_a: create_node_network(), node_b: create_node_network()},
        node_capabilities={
            node_a: _node_caps(BackendName.Mlx, BackendName.LlamaCpp),
            node_b: _node_caps(BackendName.Mlx, BackendName.LlamaCpp),
        },
    )

    instance = next(iter(placements.values()))
    assert isinstance(instance, LlamaCppRpcInstance)
    assert instance.backend == BackendName.LlamaCpp
    assert len(instance.shard_assignments.node_to_runner) == 1
    assert instance.coordinator_node_id in {node_a, node_b}
    assert len(instance.rpc_endpoints) == 1


def test_explicit_llama_cpp_does_not_silently_downgrade_to_mlx(
    model_card: ModelCard,
) -> None:
    model_card = model_card.model_copy(update={"storage_size": Memory.from_bytes(1000)})
    topology = Topology()
    node_id = NodeId("node-missing-llama")
    topology.add_node(node_id)
    command = place_instance_command(model_card).model_copy(
        update={"backend_preference": BackendName.LlamaCpp}
    )

    with pytest.raises(ValueError, match="Requested llama_cpp backend"):
        place_instance(
            command,
            topology,
            {},
            {node_id: create_node_memory(10_000)},
            {node_id: create_node_network()},
            node_capabilities={node_id: _node_caps(BackendName.Mlx)},
        )


def _make_task(
    instance_id: InstanceId,
    status: TaskStatus = TaskStatus.Running,
) -> TextGeneration:
    return TextGeneration(
        task_id=TaskId(),
        task_status=status,
        instance_id=instance_id,
        command_id=CommandId(),
        task_params=TextGenerationTaskParams(
            model=ModelId("test-model"),
            input=[InputMessage(role="user", content=InputMessageContent("hello"))],
        ),
    )


def test_get_transition_events_delete_instance_cancels_running_tasks(
    instance: Instance,
):
    # arrange
    instance_id = InstanceId()
    current_instances: dict[InstanceId, Instance] = {instance_id: instance}
    target_instances: dict[InstanceId, Instance] = {}
    task = _make_task(instance_id, TaskStatus.Running)
    tasks = {task.task_id: task}

    # act
    events = get_transition_events(current_instances, target_instances, tasks)

    # assert – cancellation event should come before the deletion event
    assert len(events) == 2
    assert isinstance(events[0], TaskStatusUpdated)
    assert events[0].task_id == task.task_id
    assert events[0].task_status == TaskStatus.Cancelled
    assert isinstance(events[1], InstanceDeleted)
    assert events[1].instance_id == instance_id


def test_get_transition_events_delete_instance_cancels_pending_tasks(
    instance: Instance,
):
    # arrange
    instance_id = InstanceId()
    current_instances: dict[InstanceId, Instance] = {instance_id: instance}
    target_instances: dict[InstanceId, Instance] = {}
    task = _make_task(instance_id, TaskStatus.Pending)
    tasks = {task.task_id: task}

    # act
    events = get_transition_events(current_instances, target_instances, tasks)

    # assert
    assert len(events) == 2
    assert isinstance(events[0], TaskStatusUpdated)
    assert events[0].task_id == task.task_id
    assert events[0].task_status == TaskStatus.Cancelled
    assert isinstance(events[1], InstanceDeleted)


def test_get_transition_events_delete_instance_ignores_completed_tasks(
    instance: Instance,
):
    # arrange
    instance_id = InstanceId()
    current_instances: dict[InstanceId, Instance] = {instance_id: instance}
    target_instances: dict[InstanceId, Instance] = {}
    tasks = {
        t.task_id: t
        for t in [
            _make_task(instance_id, TaskStatus.Complete),
            _make_task(instance_id, TaskStatus.Failed),
            _make_task(instance_id, TaskStatus.TimedOut),
            _make_task(instance_id, TaskStatus.Cancelled),
        ]
    }

    # act
    events = get_transition_events(current_instances, target_instances, tasks)

    # assert – only the InstanceDeleted event, no cancellations
    assert len(events) == 1
    assert isinstance(events[0], InstanceDeleted)


def test_get_transition_events_delete_instance_cancels_only_matching_tasks(
    instance: Instance,
):
    # arrange
    instance_id_a = InstanceId()
    instance_id_b = InstanceId()
    current_instances: dict[InstanceId, Instance] = {
        instance_id_a: instance,
        instance_id_b: instance,
    }
    # only delete instance A, keep instance B
    target_instances: dict[InstanceId, Instance] = {instance_id_b: instance}

    task_a = _make_task(instance_id_a, TaskStatus.Running)
    task_b = _make_task(instance_id_b, TaskStatus.Running)
    tasks = {task_a.task_id: task_a, task_b.task_id: task_b}

    # act
    events = get_transition_events(current_instances, target_instances, tasks)

    # assert – only task_a should be cancelled
    cancel_events = [e for e in events if isinstance(e, TaskStatusUpdated)]
    delete_events = [e for e in events if isinstance(e, InstanceDeleted)]
    assert len(cancel_events) == 1
    assert cancel_events[0].task_id == task_a.task_id
    assert cancel_events[0].task_status == TaskStatus.Cancelled
    assert len(delete_events) == 1
    assert delete_events[0].instance_id == instance_id_a


def _make_shard_metadata(model_card: ModelCard) -> PipelineShardMetadata:
    return PipelineShardMetadata(
        model_card=model_card,
        device_rank=0,
        world_size=1,
        start_layer=0,
        end_layer=model_card.n_layers,
        n_layers=model_card.n_layers,
    )


def test_placement_prefers_cycle_with_downloaded_model(
    model_card: ModelCard,
) -> None:
    """When two cycles are otherwise equal, prefer the one with the model already downloaded."""
    topology = Topology()

    model_card = model_card.model_copy(update={"storage_size": Memory.from_bytes(500)})

    node_a = NodeId()
    node_b = NodeId()

    node_memory = {
        node_a: create_node_memory(1000),
        node_b: create_node_memory(1000),
    }
    node_network = {
        node_a: create_node_network(),
        node_b: create_node_network(),
    }

    topology.add_node(node_a)
    topology.add_node(node_b)
    # No connections between them — two single-node cycles

    shard_meta = _make_shard_metadata(model_card)

    # node_b has the model fully downloaded, node_a does not
    download_status = {
        node_b: [
            DownloadCompleted(
                node_id=node_b,
                shard_metadata=shard_meta,
                total=model_card.storage_size,
            ),
        ],
    }

    cic = place_instance_command(model_card)
    placements = place_instance(
        cic, topology, {}, node_memory, node_network, download_status=download_status
    )

    assert len(placements) == 1
    instance = list(placements.values())[0]
    assigned_nodes = set(instance.shard_assignments.node_to_runner.keys())
    assert assigned_nodes == {node_b}


def test_placement_prefers_cycle_with_higher_download_progress(
    model_card: ModelCard,
) -> None:
    """When two cycles are otherwise equal, prefer the one with more download progress."""
    topology = Topology()

    model_card = model_card.model_copy(update={"storage_size": Memory.from_bytes(1000)})

    node_a = NodeId()
    node_b = NodeId()

    node_memory = {
        node_a: create_node_memory(1000),
        node_b: create_node_memory(1000),
    }
    node_network = {
        node_a: create_node_network(),
        node_b: create_node_network(),
    }

    topology.add_node(node_a)
    topology.add_node(node_b)

    shard_meta = _make_shard_metadata(model_card)

    # node_a: 30% downloaded, node_b: 80% downloaded
    download_status = {
        node_a: [
            DownloadOngoing(
                node_id=node_a,
                shard_metadata=shard_meta,
                download_progress=DownloadProgressData(
                    total=Memory.from_bytes(1000),
                    downloaded=Memory.from_bytes(300),
                    downloaded_this_session=Memory.from_bytes(300),
                    completed_files=0,
                    total_files=1,
                    speed=0.0,
                    eta_ms=0,
                    files={},
                ),
            ),
        ],
        node_b: [
            DownloadOngoing(
                node_id=node_b,
                shard_metadata=shard_meta,
                download_progress=DownloadProgressData(
                    total=Memory.from_bytes(1000),
                    downloaded=Memory.from_bytes(800),
                    downloaded_this_session=Memory.from_bytes(800),
                    completed_files=0,
                    total_files=1,
                    speed=0.0,
                    eta_ms=0,
                    files={},
                ),
            ),
        ],
    }

    cic = place_instance_command(model_card)
    placements = place_instance(
        cic, topology, {}, node_memory, node_network, download_status=download_status
    )

    assert len(placements) == 1
    instance = list(placements.values())[0]
    assigned_nodes = set(instance.shard_assignments.node_to_runner.keys())
    assert assigned_nodes == {node_b}


def test_placement_does_not_prefer_cycle_with_failed_download(
    model_card: ModelCard,
) -> None:
    """A failed download should count as 0% — not preferred over a node with no download history."""
    topology = Topology()

    model_card = model_card.model_copy(update={"storage_size": Memory.from_bytes(500)})

    node_a = NodeId()
    node_b = NodeId()

    # node_a has slightly more RAM so it would win on the RAM tiebreaker
    node_memory = {
        node_a: create_node_memory(1001),
        node_b: create_node_memory(1000),
    }
    node_network = {
        node_a: create_node_network(),
        node_b: create_node_network(),
    }

    topology.add_node(node_a)
    topology.add_node(node_b)

    shard_meta = _make_shard_metadata(model_card)

    # node_b has a failed download — should not be preferred
    download_status = {
        node_b: [
            DownloadFailed(
                node_id=node_b,
                shard_metadata=shard_meta,
                error_message="connection reset",
            ),
        ],
    }

    cic = place_instance_command(model_card)
    placements = place_instance(
        cic, topology, {}, node_memory, node_network, download_status=download_status
    )

    assert len(placements) == 1
    instance = list(placements.values())[0]
    assigned_nodes = set(instance.shard_assignments.node_to_runner.keys())
    # node_a should win on RAM tiebreaker since failed download scores 0.0
    assert assigned_nodes == {node_a}
