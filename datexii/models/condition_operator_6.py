from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.condition_operator_3 import ConditionOperator3

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class ConditionOperator6:
    class Meta:
        name = "_ConditionOperator"

    value: ConditionOperator3 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
