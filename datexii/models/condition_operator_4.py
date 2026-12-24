from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.condition_operator_1 import ConditionOperator1

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class ConditionOperator4:
    class Meta:
        name = "_ConditionOperator"

    value: ConditionOperator1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
