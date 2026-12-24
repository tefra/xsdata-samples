from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.parking_vacant_spaces_enum_1 import (
    ParkingVacantSpacesEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class ParkingVacantSpacesEnum2:
    class Meta:
        name = "_ParkingVacantSpacesEnum"

    value: ParkingVacantSpacesEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
