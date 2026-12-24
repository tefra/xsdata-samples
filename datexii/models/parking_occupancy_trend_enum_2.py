from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.parking_occupancy_trend_enum_1 import (
    ParkingOccupancyTrendEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class ParkingOccupancyTrendEnum2:
    class Meta:
        name = "_ParkingOccupancyTrendEnum"

    value: ParkingOccupancyTrendEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
