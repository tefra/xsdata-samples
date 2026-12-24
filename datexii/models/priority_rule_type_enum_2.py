from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.priority_rule_type_enum_1 import PriorityRuleTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class PriorityRuleTypeEnum2:
    class Meta:
        name = "_PriorityRuleTypeEnum"

    value: PriorityRuleTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
