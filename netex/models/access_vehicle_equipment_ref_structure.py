from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_access_vehicle_equipment_ref_structure_type import (
    NameOfClassAccessVehicleEquipmentRefStructureType,
)
from .vehicle_equipment_ref_structure import VehicleEquipmentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AccessVehicleEquipmentRefStructure(VehicleEquipmentRefStructure):
    """
    Type for a reference to an ACCESS VEHICLE EQUIPMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            AccessVehicleEquipmentRefStructure
    """

    name_of_ref_class: NameOfClassAccessVehicleEquipmentRefStructureType = field(
        default=NameOfClassAccessVehicleEquipmentRefStructureType.ACCESS_VEHICLE_EQUIPMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
