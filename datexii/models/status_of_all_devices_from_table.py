from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.device_table_reference import DeviceTableReference
from datexii.models.extension_type import ExtensionType
from datexii.models.status import Status

__NAMESPACE__ = "http://datex2.eu/schema/3/faultAndStatus"


@dataclass(kw_only=True)
class StatusOfAllDevicesFromTable:
    device_table_reference: DeviceTableReference = field(
        metadata={
            "name": "deviceTableReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        }
    )
    status: list[Status] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
            "min_occurs": 1,
        },
    )
    status_of_all_devices_from_table_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_statusOfAllDevicesFromTableExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
