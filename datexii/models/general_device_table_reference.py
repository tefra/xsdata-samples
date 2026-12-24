from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.device_table_reference import DeviceTableReference
from datexii.models.device_table_versioned_reference import (
    DeviceTableVersionedReference,
)
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/faultAndStatus"


@dataclass(kw_only=True)
class GeneralDeviceTableReference(DeviceTableReference):
    device_table_reference: DeviceTableVersionedReference = field(
        metadata={
            "name": "deviceTableReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        }
    )
    general_device_table_reference_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_generalDeviceTableReferenceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
