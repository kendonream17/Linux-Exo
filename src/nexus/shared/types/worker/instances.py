from enum import Enum

from pydantic import Field, field_validator, model_validator

from nexus.shared.models.model_cards import ModelTask
from nexus.shared.types.common import BackendName, Host, Id, NodeId, PlacementPolicy
from nexus.shared.types.worker.runners import RunnerId, ShardAssignments, ShardMetadata
from nexus.utils.pydantic_ext import FrozenModel, TaggedModel


class InstanceId(Id):
    pass


class InstanceMeta(str, Enum):
    MlxRing = "MlxRing"
    MlxJaccl = "MlxJaccl"


class BaseInstance(TaggedModel):
    instance_id: InstanceId
    shard_assignments: ShardAssignments
    backend: BackendName = BackendName.Mlx
    placement_policy: PlacementPolicy = PlacementPolicy.Balanced

    @field_validator("backend", mode="before")
    @classmethod
    def _validate_backend(cls, v: BackendName | str) -> BackendName:
        return v if isinstance(v, BackendName) else BackendName(v)

    @field_validator("placement_policy", mode="before")
    @classmethod
    def _validate_placement_policy(
        cls, v: PlacementPolicy | str
    ) -> PlacementPolicy:
        return v if isinstance(v, PlacementPolicy) else PlacementPolicy(v)

    def shard(self, runner_id: RunnerId) -> ShardMetadata | None:
        return self.shard_assignments.runner_to_shard.get(runner_id, None)


class MlxRingInstance(BaseInstance):
    hosts_by_node: dict[NodeId, list[Host]]
    ephemeral_port: int


class MlxJacclInstance(BaseInstance):
    jaccl_devices: list[list[str | None]]
    jaccl_coordinators: dict[NodeId, str]


class LlamaCppRpcInstance(BaseInstance):
    coordinator_node_id: NodeId
    rpc_endpoints: dict[NodeId, Host]
    llama_server_port: int
    llama_server_extra_args: list[str] = Field(default_factory=list)


# TODO: Single node instance
Instance = MlxRingInstance | MlxJacclInstance | LlamaCppRpcInstance


class BoundInstance(FrozenModel):
    instance: Instance
    bound_runner_id: RunnerId
    bound_node_id: NodeId

    @property
    def bound_shard(self) -> ShardMetadata:
        shard = self.instance.shard(self.bound_runner_id)
        assert shard is not None
        return shard

    @property
    def is_image_model(self) -> bool:
        return (
            ModelTask.TextToImage in self.bound_shard.model_card.tasks
            or ModelTask.ImageToImage in self.bound_shard.model_card.tasks
        )

    @model_validator(mode="after")
    def validate_shard_exists(self) -> "BoundInstance":
        assert (
            self.bound_runner_id in self.instance.shard_assignments.runner_to_shard
        ), (
            "Bound Instance must be constructed with a runner_id that is in the instances assigned shards"
        )
        return self
