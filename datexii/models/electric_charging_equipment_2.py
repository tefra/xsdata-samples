from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.electric_charging_point_2 import ElectricChargingPoint2
from datexii.models.extension_type import ExtensionType
from datexii.models.supplemental_facility_2 import SupplementalFacility2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class ElectricChargingEquipment2(SupplementalFacility2):
    class Meta:
        name = "ElectricChargingEquipment"

    electric_charging_point: ElectricChargingPoint2 = field(
        metadata={
            "name": "electricChargingPoint",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        }
    )
    electric_charging_equipment_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_electricChargingEquipmentExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
