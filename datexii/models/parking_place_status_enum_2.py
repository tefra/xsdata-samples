from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.parking_place_status_enum_1 import ParkingPlaceStatusEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class ParkingPlaceStatusEnum2:
    class Meta:
        name = "_ParkingPlaceStatusEnum"

    value: ParkingPlaceStatusEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
