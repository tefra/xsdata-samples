from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.condition_2 import Condition2
from datexii.models.extension_type import ExtensionType
from datexii.models.traffic_type_enum_2 import TrafficTypeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/reroutingManagementEnhanced"


@dataclass(kw_only=True)
class TrafficTypeCondition(Condition2):
    traffic_type: list[TrafficTypeEnum2] = field(
        default_factory=list,
        metadata={
            "name": "trafficType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    traffic_type_condition_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_trafficTypeConditionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
