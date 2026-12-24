from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.organisation_1 import Organisation1
from datexii.models.vms_controller_versioned_reference_2 import (
    VmsControllerVersionedReference2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class ParkingVms:
    vms_used_to_manage_parking: VmsControllerVersionedReference2 = field(
        metadata={
            "name": "vmsUsedToManageParking",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    vms_operator: Organisation1 | None = field(
        default=None,
        metadata={
            "name": "vmsOperator",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    parking_vms_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_parkingVmsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
