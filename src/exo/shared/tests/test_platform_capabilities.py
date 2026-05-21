from datetime import datetime, timezone

import pytest

from exo.shared.apply import apply
from exo.shared.types.common import BackendName, Host, NodeId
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


@pytest.mark.asyncio
async def test_platform_capabilities_include_llama_cpp_runtime(monkeypatch):
    monkeypatch.setattr(
        "exo.utils.info_gatherer.info_gatherer.llama_server_binary",
        lambda: "/usr/bin/llama-server",
    )
    monkeypatch.setattr(
        "exo.utils.info_gatherer.info_gatherer.llama_rpc_server_binary",
        lambda: "/usr/bin/rpc-server",
    )
    monkeypatch.setattr(
        "exo.utils.info_gatherer.info_gatherer.llama_cpp_available",
        lambda: True,
    )
    monkeypatch.setattr(
        "exo.utils.info_gatherer.info_gatherer.linux_nvidia_gpu_available",
        lambda: False,
    )

    info = await PlatformCapabilities.gather(
        llama_rpc_endpoint=Host(ip="10.0.0.2", port=50052),
        llama_rpc_cache_enabled=True,
    )

    caps = info.capabilities
    assert BackendName.LlamaCpp in caps.backend_availability
    assert caps.llama_cpp_available is True
    assert caps.llama_server_available is True
    assert caps.llama_rpc_server_available is True
    assert caps.llama_rpc_endpoint == Host(ip="10.0.0.2", port=50052)
    assert caps.llama_rpc_cache_enabled is True
