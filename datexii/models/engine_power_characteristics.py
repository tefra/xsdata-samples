from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.comparison_operator_enum_2 import ComparisonOperatorEnum2
from datexii.models.extension_type import ExtensionType
from datexii.models.power_unit_of_measure_enum_2 import PowerUnitOfMeasureEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/commonExtension"


@dataclass(kw_only=True)
class EnginePowerCharacteristics:
    comparison_operator: ComparisonOperatorEnum2 = field(
        metadata={
            "name": "comparisonOperator",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        }
    )
    engine_power: float = field(
        metadata={
            "name": "enginePower",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        }
    )
    unit_of_measure: PowerUnitOfMeasureEnum2 = field(
        metadata={
            "name": "unitOfMeasure",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        }
    )
    engine_power_characteristics_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_enginePowerCharacteristicsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
