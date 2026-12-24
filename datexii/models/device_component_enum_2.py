from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.device_component_enum_1 import DeviceComponentEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/faultAndStatus"


@dataclass(kw_only=True)
class DeviceComponentEnum2:
    class Meta:
        name = "_DeviceComponentEnum"

    value: DeviceComponentEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
