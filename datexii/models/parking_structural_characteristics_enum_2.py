from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.parking_structural_characteristics_enum_1 import (
    ParkingStructuralCharacteristicsEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class ParkingStructuralCharacteristicsEnum2:
    class Meta:
        name = "_ParkingStructuralCharacteristicsEnum"

    value: ParkingStructuralCharacteristicsEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
