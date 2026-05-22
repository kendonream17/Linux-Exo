from collections.abc import Mapping, Sequence
from datetime import datetime
from typing import Any, cast

from pydantic import ConfigDict, Field, field_serializer, field_validator
from pydantic.alias_generators import to_camel

from nexus.shared.models.model_cards import ModelCard
from nexus.shared.topology import Topology, TopologySnapshot
from nexus.shared.types.common import ModelId, NodeId
from nexus.shared.types.instance_link import InstanceLink, InstanceLinkId
from nexus.shared.types.profiling import (
    DiskUsage,
    MemoryUsage,
    NodeCapabilities,
    NodeIdentity,
    NodeNetworkInfo,
    SystemPerformanceProfile,
)
from nexus.shared.types.tasks import Task, TaskId
from nexus.shared.types.worker.downloads import DownloadProgress
from nexus.shared.types.worker.instances import Instance, InstanceId
from nexus.shared.types.worker.runners import RunnerId, RunnerStatus
from nexus.utils.pydantic_ext import FrozenModel


class State(FrozenModel):
    """Global system state.

    The :class:`Topology` instance is encoded/decoded via an immutable
    :class:`~shared.topology.TopologySnapshot` to ensure compatibility with
    standard JSON serialisation.
    """

    model_config = ConfigDict(
        alias_generator=to_camel,
        validate_by_name=True,
        extra="forbid",
        # I want to reenable this ASAP, but it's causing an issue with TaskStatus
        strict=True,
        arbitrary_types_allowed=True,
    )
    instances: Mapping[InstanceId, Instance] = {}
    runners: Mapping[RunnerId, RunnerStatus] = {}
    downloads: Mapping[NodeId, Sequence[DownloadProgress]] = {}
    tasks: Mapping[TaskId, Task] = {}
    last_seen: Mapping[NodeId, datetime] = {}
    topology: Topology = Field(default_factory=Topology)
    last_event_applied_idx: int = Field(default=-1, ge=-1)

    # Granular node state mappings (update independently at different frequencies)
    node_identities: Mapping[NodeId, NodeIdentity] = {}
    node_memory: Mapping[NodeId, MemoryUsage] = {}
    node_disk: Mapping[NodeId, DiskUsage] = {}
    node_system: Mapping[NodeId, SystemPerformanceProfile] = {}
    node_network: Mapping[NodeId, NodeNetworkInfo] = {}
    node_capabilities: Mapping[NodeId, NodeCapabilities] = {}

    instance_links: Mapping[InstanceLinkId, InstanceLink] = {}
    prefill_server_ports: Mapping[RunnerId, int] = {}

    # User-added model cards. Workers can reconcile their on-disk custom card cache
    custom_model_cards: Mapping[ModelId, ModelCard] = {}

    @field_serializer("topology", mode="plain")
    def _encode_topology(self, value: Topology) -> TopologySnapshot:
        return value.to_snapshot()

    @field_validator("topology", mode="before")
    @classmethod
    def _deserialize_topology(cls, value: object) -> Topology:  # noqa: D401 – Pydantic validator signature
        """Convert an incoming *value* into a :class:`Topology` instance.

        Accepts either an already constructed :class:`Topology` or a mapping
        representing :class:`~shared.topology.TopologySnapshot`.
        """

        if isinstance(value, Topology):
            return value

        if isinstance(value, Mapping):  # likely a snapshot-dict coming from JSON
            snapshot = TopologySnapshot(**cast(dict[str, Any], value))  # type: ignore[arg-type]
            return Topology.from_snapshot(snapshot)

        raise TypeError("Invalid representation for Topology field in State")
