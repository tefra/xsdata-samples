from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.condition_1 import Condition1
from datexii.models.extension_type import ExtensionType
from datexii.models.non_vehicular_road_user_type_enum_3 import (
    NonVehicularRoadUserTypeEnum3,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class NonVehicularRoadUserCondition(Condition1):
    non_vehicular_road_user: NonVehicularRoadUserTypeEnum3 = field(
        metadata={
            "name": "nonVehicularRoadUser",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        }
    )
    non_vehicular_road_user_condition_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_nonVehicularRoadUserConditionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
