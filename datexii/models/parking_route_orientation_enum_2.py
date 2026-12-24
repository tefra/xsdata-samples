from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.parking_route_orientation_enum_1 import (
    ParkingRouteOrientationEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class ParkingRouteOrientationEnum2:
    class Meta:
        name = "_ParkingRouteOrientationEnum"

    value: ParkingRouteOrientationEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
