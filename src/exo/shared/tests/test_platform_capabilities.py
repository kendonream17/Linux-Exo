from datetime import datetime, timezone

from exo.shared.apply import apply
from exo.shared.types.common import NodeId
from exo.shared.types.events import IndexedEvent, NodeGatheredInfo
from exo.shared.types.profiling import NodeCapabilities
from exo.shared.types.state import State
from exo.utils.info_gatherer.info_gatherer import PlatformCapabilities


def test_platform_capabilities_update_node_state():
    node_id = NodeId()
    event = IndexedEvent(
        idx=0,
        event=NodeGatheredInfo(
            node_id=node_id,
            when=datetime.now(tz=timezone.utc).isoformat(),
            info=PlatformCapabilities(
                capabilities=NodeCapabilities(
                    platform="linux",
                    cpu_inference=True,
                    socket_distributed=True,
                    rdma=False,
                    gpu_acceleration=False,
                    notes=("Ubuntu CPU milestone",),
                )
            ),
        ),
    )

    state = apply(State(), event)

    assert state.node_capabilities[node_id].platform == "linux"
    assert state.node_capabilities[node_id].cpu_inference is True
    assert state.node_capabilities[node_id].rdma is False
