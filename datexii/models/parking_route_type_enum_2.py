from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.parking_route_type_enum_1 import ParkingRouteTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class ParkingRouteTypeEnum2:
    class Meta:
        name = "_ParkingRouteTypeEnum"

    value: ParkingRouteTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
