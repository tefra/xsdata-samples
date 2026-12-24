from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.travel_time_type_enum_1 import TravelTimeTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class TravelTimeTypeEnum2:
    class Meta:
        name = "_TravelTimeTypeEnum"

    value: TravelTimeTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
