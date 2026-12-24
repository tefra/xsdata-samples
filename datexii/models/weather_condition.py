from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.condition_1 import Condition1
from datexii.models.extension_type import ExtensionType
from datexii.models.weather_related_road_condition_type_enum_2 import (
    WeatherRelatedRoadConditionTypeEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class WeatherCondition(Condition1):
    weather_condition_type: WeatherRelatedRoadConditionTypeEnum2 = field(
        metadata={
            "name": "weatherConditionType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        }
    )
    weather_condition_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_weatherConditionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
