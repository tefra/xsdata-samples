from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.comparison_operator_enum_2 import ComparisonOperatorEnum2
from datexii.models.extension_type import ExtensionType
from datexii.models.non_negative_integer_comparison import (
    NonNegativeIntegerComparison,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/commonExtension"


@dataclass(kw_only=True)
class AgeCharacteristic:
    comparison_operator: ComparisonOperatorEnum2 = field(
        metadata={
            "name": "comparisonOperator",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        }
    )
    year_of_first_registration: int | None = field(
        default=None,
        metadata={
            "name": "yearOfFirstRegistration",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
    year_of_last_registration: int | None = field(
        default=None,
        metadata={
            "name": "yearOfLastRegistration",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
    vehicle_age: NonNegativeIntegerComparison | None = field(
        default=None,
        metadata={
            "name": "vehicleAge",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
    age_characteristic_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_ageCharacteristicExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
