from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.parking_space_occupancy_detection_enum_1 import (
    ParkingSpaceOccupancyDetectionEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class ParkingSpaceOccupancyDetectionEnum2:
    class Meta:
        name = "_ParkingSpaceOccupancyDetectionEnum"

    value: ParkingSpaceOccupancyDetectionEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
