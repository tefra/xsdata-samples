from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.comparison_operator_enum_2 import ComparisonOperatorEnum2
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class HeightCharacteristic:
    comparison_operator: ComparisonOperatorEnum2 = field(
        metadata={
            "name": "comparisonOperator",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    vehicle_height: float = field(
        metadata={
            "name": "vehicleHeight",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    height_characteristic_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_heightCharacteristicExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
