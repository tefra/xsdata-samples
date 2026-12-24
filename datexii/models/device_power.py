from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.device_health_enum_2 import DeviceHealthEnum2
from datexii.models.extension_type import ExtensionType
from datexii.models.power_source_enum_2 import PowerSourceEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/faultAndStatus"


@dataclass(kw_only=True)
class DevicePower:
    health: DeviceHealthEnum2 = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        }
    )
    source_type: PowerSourceEnum2 = field(
        metadata={
            "name": "sourceType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        }
    )
    device_power_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_devicePowerExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
