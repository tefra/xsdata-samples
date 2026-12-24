from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_vehicle_equipment_profile_ref_structure_type import (
    NameOfClassVehicleEquipmentProfileRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleEquipmentProfileRefStructure(VersionOfObjectRefStructure):
    name_of_ref_class: NameOfClassVehicleEquipmentProfileRefStructureType = field(
        default=NameOfClassVehicleEquipmentProfileRefStructureType.VEHICLE_EQUIPMENT_PROFILE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
