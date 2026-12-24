from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.parking_occupancy_enum_1 import ParkingOccupancyEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class ParkingOccupancyEnum2:
    class Meta:
        name = "_ParkingOccupancyEnum"

    value: ParkingOccupancyEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
