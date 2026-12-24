from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.condition_2 import Condition2
from datexii.models.extension_type import ExtensionType
from datexii.models.vehicle_characteristics import VehicleCharacteristics

__NAMESPACE__ = "http://datex2.eu/schema/3/reroutingManagementEnhanced"


@dataclass(kw_only=True)
class VehicleCondition2(Condition2):
    class Meta:
        name = "VehicleCondition"

    vehicle_characteristics: VehicleCharacteristics = field(
        metadata={
            "name": "vehicleCharacteristics",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        }
    )
    vehicle_condition_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_vehicleConditionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
