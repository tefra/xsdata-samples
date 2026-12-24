from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.parking_mode_enum_1 import ParkingModeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class ParkingModeEnum2:
    class Meta:
        name = "_ParkingModeEnum"

    value: ParkingModeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
