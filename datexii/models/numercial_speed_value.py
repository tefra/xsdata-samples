from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.speed_limit import SpeedLimit
from datexii.models.unit_of_speed_enum_2 import UnitOfSpeedEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class NumercialSpeedValue(SpeedLimit):
    numerical_value: int = field(
        metadata={
            "name": "numericalValue",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        }
    )
    unit_of_measure: UnitOfSpeedEnum2 = field(
        metadata={
            "name": "unitOfMeasure",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        }
    )
    numercial_speed_value_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_numercialSpeedValueExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
