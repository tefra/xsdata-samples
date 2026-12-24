from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.parking_conditions_enum_1 import ParkingConditionsEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class ParkingConditionsEnum2:
    class Meta:
        name = "_ParkingConditionsEnum"

    value: ParkingConditionsEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
