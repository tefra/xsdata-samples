from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.road_surface_condition_measurements import (
    RoadSurfaceConditionMeasurements,
)
from datexii.models.weather_data import WeatherData
from datexii.models.weather_related_road_condition_type_enum_2 import (
    WeatherRelatedRoadConditionTypeEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class RoadSurfaceConditionInformation(WeatherData):
    weather_related_road_condition_type: list[
        WeatherRelatedRoadConditionTypeEnum2
    ] = field(
        default_factory=list,
        metadata={
            "name": "weatherRelatedRoadConditionType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    road_surface_condition_measurements: RoadSurfaceConditionMeasurements = (
        field(
            metadata={
                "name": "roadSurfaceConditionMeasurements",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/roadTrafficData",
            }
        )
    )
    road_surface_condition_information_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_roadSurfaceConditionInformationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
