from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.extension_type import ExtensionType
from siri.models.road_conditions import RoadConditions
from siri.models.road_surface_condition_measurements import (
    RoadSurfaceConditionMeasurements,
)
from siri.models.weather_related_road_condition_type_enum import (
    WeatherRelatedRoadConditionTypeEnum,
)

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class WeatherRelatedRoadConditions(RoadConditions):
    weather_related_road_condition_type: list[
        WeatherRelatedRoadConditionTypeEnum
    ] = field(
        default_factory=list,
        metadata={
            "name": "weatherRelatedRoadConditionType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
            "min_occurs": 1,
        },
    )
    road_surface_condition_measurements: (
        RoadSurfaceConditionMeasurements | None
    ) = field(
        default=None,
        metadata={
            "name": "roadSurfaceConditionMeasurements",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    weather_related_road_conditions_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "weatherRelatedRoadConditionsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
