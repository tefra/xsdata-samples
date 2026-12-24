from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.device_fault import DeviceFault
from datexii.models.device_reference import DeviceReference
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/faultAndStatus"


@dataclass(kw_only=True)
class AllFaultsOfSingleDevice:
    operating_properly_since: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "operatingProperlySince",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
    device_reference: DeviceReference = field(
        metadata={
            "name": "deviceReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        }
    )
    device_fault: list[DeviceFault] = field(
        default_factory=list,
        metadata={
            "name": "deviceFault",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
    all_faults_of_single_device_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_allFaultsOfSingleDeviceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
