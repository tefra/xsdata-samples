from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.non_vehicular_road_user_type_enum_1 import (
    NonVehicularRoadUserTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class NonVehicularRoadUserTypeEnum3:
    class Meta:
        name = "_NonVehicularRoadUserTypeEnum"

    value: NonVehicularRoadUserTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
