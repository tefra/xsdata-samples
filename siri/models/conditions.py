from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.driving_condition_type_enum import DrivingConditionTypeEnum
from siri.models.extension_type import ExtensionType
from siri.models.traffic_element import TrafficElement

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class Conditions(TrafficElement):
    driving_condition_type: DrivingConditionTypeEnum | None = field(
        default=None,
        metadata={
            "name": "drivingConditionType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    conditions_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "conditionsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
