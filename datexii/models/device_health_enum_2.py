from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.device_health_enum_1 import DeviceHealthEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/faultAndStatus"


@dataclass(kw_only=True)
class DeviceHealthEnum2:
    class Meta:
        name = "_DeviceHealthEnum"

    value: DeviceHealthEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
