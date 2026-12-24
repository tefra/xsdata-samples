from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.condition_1 import Condition1
from datexii.models.extension_type import ExtensionType
from datexii.models.standing_or_parking_condition_type_enum_2 import (
    StandingOrParkingConditionTypeEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class StandingOrParkingCondition(Condition1):
    standing_or_parking_condition_type: StandingOrParkingConditionTypeEnum2 = (
        field(
            metadata={
                "name": "standingOrParkingConditionType",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/trafficRegulation",
            }
        )
    )
    standing_or_parking_condition_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_standingOrParkingConditionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
