from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.comparison_operator_enum_1 import ComparisonOperatorEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class ComparisonOperatorEnum2:
    class Meta:
        name = "_ComparisonOperatorEnum"

    value: ComparisonOperatorEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
