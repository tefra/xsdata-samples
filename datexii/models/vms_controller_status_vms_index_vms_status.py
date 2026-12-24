from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.vms_status import VmsStatus

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class VmsControllerStatusVmsIndexVmsStatus:
    class Meta:
        name = "_VmsControllerStatusVmsIndexVmsStatus"

    vms_status: VmsStatus = field(
        metadata={
            "name": "vmsStatus",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        }
    )
    vms_index: int = field(
        metadata={
            "name": "vmsIndex",
            "type": "Attribute",
        }
    )
