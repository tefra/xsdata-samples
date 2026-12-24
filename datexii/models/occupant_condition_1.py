from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.condition_1 import Condition1
from datexii.models.extension_type import ExtensionType
from datexii.models.non_negative_integer_comparison import (
    NonNegativeIntegerComparison,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class OccupantCondition1(Condition1):
    class Meta:
        name = "OccupantCondition"

    number_of_occupants: NonNegativeIntegerComparison = field(
        metadata={
            "name": "numberOfOccupants",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        }
    )
    occupant_condition_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_occupantConditionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
