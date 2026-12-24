from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.device_table_reference import DeviceTableReference
from datexii.models.extension_type import ExtensionType
from datexii.models.vms_controller_table_versioned_reference_2 import (
    VmsControllerTableVersionedReference2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/faultAndStatus"


@dataclass(kw_only=True)
class VmsUnitTableReference(DeviceTableReference):
    vms_unit_table_reference: VmsControllerTableVersionedReference2 = field(
        metadata={
            "name": "vmsUnitTableReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        }
    )
    vms_unit_table_reference_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_vmsUnitTableReferenceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
