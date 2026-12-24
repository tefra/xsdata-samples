from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.road_surface_condition_measurements import (
    RoadSurfaceConditionMeasurements,
)
from datexii.models.road_surface_conditions import RoadSurfaceConditions
from datexii.models.weather_related_road_condition_type_enum_2 import (
    WeatherRelatedRoadConditionTypeEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class WeatherRelatedRoadConditions(RoadSurfaceConditions):
    weather_related_road_condition_type: list[
        WeatherRelatedRoadConditionTypeEnum2
    ] = field(
        default_factory=list,
        metadata={
            "name": "weatherRelatedRoadConditionType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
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
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    weather_related_road_conditions_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_weatherRelatedRoadConditionsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
