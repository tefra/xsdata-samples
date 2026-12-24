from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.parking_space_convenience_enum_1 import (
    ParkingSpaceConvenienceEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class ParkingSpaceConvenienceEnum2:
    class Meta:
        name = "_ParkingSpaceConvenienceEnum"

    value: ParkingSpaceConvenienceEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
