from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.condition_1 import Condition1
from datexii.models.extension_type import ExtensionType
from datexii.models.road_type_enum_3 import RoadTypeEnum3

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class RoadCondition(Condition1):
    road_type: RoadTypeEnum3 = field(
        metadata={
            "name": "roadType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        }
    )
    road_condition_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_roadConditionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
