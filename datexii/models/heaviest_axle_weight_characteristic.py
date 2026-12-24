from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.comparison_operator_enum_2 import ComparisonOperatorEnum2
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class HeaviestAxleWeightCharacteristic:
    comparison_operator: ComparisonOperatorEnum2 = field(
        metadata={
            "name": "comparisonOperator",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    heaviest_axle_weight: float = field(
        metadata={
            "name": "heaviestAxleWeight",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    heaviest_axle_weight_characteristic_extension: ExtensionType | None = (
        field(
            default=None,
            metadata={
                "name": "_heaviestAxleWeightCharacteristicExtension",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/common",
            },
        )
    )
