from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.comparison_operator_enum_2 import ComparisonOperatorEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/commonExtension"


@dataclass(kw_only=True)
class EmissionsExtension:
    comparison_operator: ComparisonOperatorEnum2 = field(
        metadata={
            "name": "comparisonOperator",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        }
    )
