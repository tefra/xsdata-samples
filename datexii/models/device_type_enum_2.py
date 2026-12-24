from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.device_type_enum_1 import DeviceTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/faultAndStatus"


@dataclass(kw_only=True)
class DeviceTypeEnum2:
    class Meta:
        name = "_DeviceTypeEnum"

    value: DeviceTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
