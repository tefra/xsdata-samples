from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from datexii.models.extension_type import ExtensionType
from datexii.models.unit_of_speed_enum_2 import UnitOfSpeedEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/commonExtension"


@dataclass(kw_only=True)
class Speed:
    numeric_value: Decimal = field(
        metadata={
            "name": "numericValue",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        }
    )
    unit_of_measure: UnitOfSpeedEnum2 = field(
        metadata={
            "name": "unitOfMeasure",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        }
    )
    speed_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_speedExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
