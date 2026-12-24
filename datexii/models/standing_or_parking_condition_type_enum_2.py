from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.standing_or_parking_condition_type_enum_1 import (
    StandingOrParkingConditionTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class StandingOrParkingConditionTypeEnum2:
    class Meta:
        name = "_StandingOrParkingConditionTypeEnum"

    value: StandingOrParkingConditionTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
