from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.driving_condition_type_enum_2 import (
    DrivingConditionTypeEnum2,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.traffic_element import TrafficElement

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class Conditions(TrafficElement):
    driving_condition_type: DrivingConditionTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "drivingConditionType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    conditions_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_conditionsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
