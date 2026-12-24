from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.comparison_operator_enum_2 import ComparisonOperatorEnum2
from datexii.models.emission_type_enum_2 import EmissionTypeEnum2
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/commonExtension"


@dataclass(kw_only=True)
class NumericalEmissionValues:
    emission_type: EmissionTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "emissionType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
    value: float | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
    comparison_operator: ComparisonOperatorEnum2 | None = field(
        default=None,
        metadata={
            "name": "comparisonOperator",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
    numerical_emission_values_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_numericalEmissionValuesExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
