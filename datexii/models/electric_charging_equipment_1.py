from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.electric_charging_point_1 import ElectricChargingPoint1
from datexii.models.extension_type import ExtensionType
from datexii.models.supplemental_facility_1 import SupplementalFacility1

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class ElectricChargingEquipment1(SupplementalFacility1):
    class Meta:
        name = "ElectricChargingEquipment"

    electric_charging_point: ElectricChargingPoint1 = field(
        metadata={
            "name": "electricChargingPoint",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        }
    )
    electric_charging_equipment_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_electricChargingEquipmentExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
