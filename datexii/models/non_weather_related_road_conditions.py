from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.non_weather_related_road_condition_type_enum_2 import (
    NonWeatherRelatedRoadConditionTypeEnum2,
)
from datexii.models.road_surface_conditions import RoadSurfaceConditions

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class NonWeatherRelatedRoadConditions(RoadSurfaceConditions):
    non_weather_related_road_condition_type: list[
        NonWeatherRelatedRoadConditionTypeEnum2
    ] = field(
        default_factory=list,
        metadata={
            "name": "nonWeatherRelatedRoadConditionType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
            "min_occurs": 1,
        },
    )
    non_weather_related_road_conditions_extension: ExtensionType | None = (
        field(
            default=None,
            metadata={
                "name": "_nonWeatherRelatedRoadConditionsExtension",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/situation",
            },
        )
    )
