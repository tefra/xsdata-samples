from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.device_reference import DeviceReference
from datexii.models.device_versioned_reference import DeviceVersionedReference
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/faultAndStatus"


@dataclass(kw_only=True)
class GeneralDeviceReference(DeviceReference):
    device_reference: DeviceVersionedReference = field(
        metadata={
            "name": "deviceReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        }
    )
    general_device_reference_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_generalDeviceReferenceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
