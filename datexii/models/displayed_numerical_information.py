from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from datexii.models.displayed_numerical_information_type_enum_2 import (
    DisplayedNumericalInformationTypeEnum2,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.unit_of_measure_enum_2 import UnitOfMeasureEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class DisplayedNumericalInformation:
    numerical_information_type: DisplayedNumericalInformationTypeEnum2 = field(
        metadata={
            "name": "numericalInformationType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        }
    )
    numeric_value: Decimal = field(
        metadata={
            "name": "numericValue",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        }
    )
    unit_of_measure: UnitOfMeasureEnum2 = field(
        metadata={
            "name": "unitOfMeasure",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        }
    )
    displayed_numerical_information_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_displayedNumericalInformationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
