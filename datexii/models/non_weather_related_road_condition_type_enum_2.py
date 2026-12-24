from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.non_weather_related_road_condition_type_enum_1 import (
    NonWeatherRelatedRoadConditionTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class NonWeatherRelatedRoadConditionTypeEnum2:
    class Meta:
        name = "_NonWeatherRelatedRoadConditionTypeEnum"

    value: NonWeatherRelatedRoadConditionTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
