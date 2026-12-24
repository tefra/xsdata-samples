from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.all_faults_of_single_device import AllFaultsOfSingleDevice
from datexii.models.device_table_reference import DeviceTableReference
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/faultAndStatus"


@dataclass(kw_only=True)
class FaultsOfAllDevicesFromTable:
    device_table_reference: DeviceTableReference = field(
        metadata={
            "name": "deviceTableReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        }
    )
    all_faults_of_single_device: list[AllFaultsOfSingleDevice] = field(
        default_factory=list,
        metadata={
            "name": "allFaultsOfSingleDevice",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
            "min_occurs": 1,
        },
    )
    faults_of_all_devices_from_table_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_faultsOfAllDevicesFromTableExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
