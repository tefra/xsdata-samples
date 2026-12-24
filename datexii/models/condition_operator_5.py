from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.condition_operator_2 import ConditionOperator2

__NAMESPACE__ = "http://datex2.eu/schema/3/reroutingManagementEnhanced"


@dataclass(kw_only=True)
class ConditionOperator5:
    class Meta:
        name = "_ConditionOperator"

    value: ConditionOperator2 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
