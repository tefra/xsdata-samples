from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.device_reference import DeviceReference
from datexii.models.extension_type import ExtensionType
from datexii.models.vms_controller_versioned_reference_3 import (
    VmsControllerVersionedReference3,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/faultAndStatus"


@dataclass(kw_only=True)
class VmsUnitReference(DeviceReference):
    vms_unit_reference: VmsControllerVersionedReference3 = field(
        metadata={
            "name": "vmsUnitReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        }
    )
    vms_unit_reference_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_vmsUnitReferenceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
