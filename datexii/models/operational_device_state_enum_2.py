from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.operational_device_state_enum_1 import (
    OperationalDeviceStateEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/faultAndStatus"


@dataclass(kw_only=True)
class OperationalDeviceStateEnum2:
    class Meta:
        name = "_OperationalDeviceStateEnum"

    value: OperationalDeviceStateEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
