from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.comparison_operator_enum_2 import ComparisonOperatorEnum2
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/commonExtension"


@dataclass(kw_only=True)
class NonNegativeIntegerComparison:
    comparison_operator: ComparisonOperatorEnum2 = field(
        metadata={
            "name": "comparisonOperator",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        }
    )
    value: int = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        }
    )
    non_negative_integer_comparison_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_nonNegativeIntegerComparisonExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
