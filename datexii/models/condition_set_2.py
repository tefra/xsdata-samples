from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.condition_2 import Condition2
from datexii.models.condition_operator_5 import ConditionOperator5
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/reroutingManagementEnhanced"


@dataclass(kw_only=True)
class ConditionSet2(Condition2):
    class Meta:
        name = "ConditionSet"

    operator: ConditionOperator5 = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        }
    )
    conditions: list[Condition2] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
            "min_occurs": 1,
        },
    )
    condition_set_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_conditionSetExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
