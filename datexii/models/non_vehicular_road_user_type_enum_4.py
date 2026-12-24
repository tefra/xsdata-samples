from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.non_vehicular_road_user_type_enum_2 import (
    NonVehicularRoadUserTypeEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/urbanExtensions"


@dataclass(kw_only=True)
class NonVehicularRoadUserTypeEnum4:
    class Meta:
        name = "_NonVehicularRoadUserTypeEnum"

    value: NonVehicularRoadUserTypeEnum2 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
