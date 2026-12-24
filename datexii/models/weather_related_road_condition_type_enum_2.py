from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.weather_related_road_condition_type_enum_1 import (
    WeatherRelatedRoadConditionTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class WeatherRelatedRoadConditionTypeEnum2:
    class Meta:
        name = "_WeatherRelatedRoadConditionTypeEnum"

    value: WeatherRelatedRoadConditionTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
