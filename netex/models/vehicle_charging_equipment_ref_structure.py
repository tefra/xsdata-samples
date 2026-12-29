from __future__ import annotations

from dataclasses import dataclass, field

from .equipment_ref_structure import EquipmentRefStructure
from .name_of_class_vehicle_charging_equipment_ref_structure_type import (
    NameOfClassVehicleChargingEquipmentRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleChargingEquipmentRefStructure(EquipmentRefStructure):
    """
    Type for a reference to an VEHICLE CHARGING EQUIPMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            VehicleChargingEquipmentRefStructure
    """

    name_of_ref_class: NameOfClassVehicleChargingEquipmentRefStructureType = field(
        default=NameOfClassVehicleChargingEquipmentRefStructureType.VEHICLE_CHARGING_EQUIPMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
