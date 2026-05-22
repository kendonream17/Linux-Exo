from nexus.shared.types.common import Id
from nexus.shared.types.worker.instances import InstanceId
from nexus.utils.pydantic_ext import FrozenModel


class InstanceLinkId(Id):
    pass


class InstanceLink(FrozenModel):
    link_id: InstanceLinkId
    prefill_instances: list[InstanceId]
    decode_instances: list[InstanceId]
