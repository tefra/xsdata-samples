from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.comparison_operator_enum_2 import ComparisonOperatorEnum2
from datexii.models.extension_type import ExtensionType
from datexii.models.weight_type_enum_2 import WeightTypeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class GrossWeightCharacteristic:
    comparison_operator: ComparisonOperatorEnum2 = field(
        metadata={
            "name": "comparisonOperator",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    gross_vehicle_weight: float = field(
        metadata={
            "name": "grossVehicleWeight",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    type_of_weight: WeightTypeEnum2 = field(
        metadata={
            "name": "typeOfWeight",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    gross_weight_characteristic_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_grossWeightCharacteristicExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
