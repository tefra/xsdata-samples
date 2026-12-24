from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.condition_3 import Condition3
from datexii.models.condition_operator_6 import ConditionOperator6
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class ConditionSet3(Condition3):
    class Meta:
        name = "ConditionSet"

    operator: ConditionOperator6 = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        }
    )
    condition: list[Condition3] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
            "min_occurs": 1,
        },
    )
    condition_set_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_conditionSetExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
