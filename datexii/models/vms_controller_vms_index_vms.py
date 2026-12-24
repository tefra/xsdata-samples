from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.vms import Vms

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class VmsControllerVmsIndexVms:
    class Meta:
        name = "_VmsControllerVmsIndexVms"

    vms: Vms = field(
        metadata={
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
