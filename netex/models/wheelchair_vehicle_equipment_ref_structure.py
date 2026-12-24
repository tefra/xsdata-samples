from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_wheelchair_vehicle_equipment_ref_structure_type import (
    NameOfClassWheelchairVehicleEquipmentRefStructureType,
)
from .vehicle_equipment_ref_structure import VehicleEquipmentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class WheelchairVehicleEquipmentRefStructure(VehicleEquipmentRefStructure):
    name_of_ref_class: NameOfClassWheelchairVehicleEquipmentRefStructureType = field(
        default=NameOfClassWheelchairVehicleEquipmentRefStructureType.WHEELCHAIR_VEHICLE_EQUIPMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
