from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_vehicle_equipment_profile_member_ref_structure_type import (
    NameOfClassVehicleEquipmentProfileMemberRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleEquipmentProfileMemberRefStructure(VersionOfObjectRefStructure):
    name_of_ref_class: NameOfClassVehicleEquipmentProfileMemberRefStructureType = field(
        default=NameOfClassVehicleEquipmentProfileMemberRefStructureType.VEHICLE_EQUIPMENT_PROFILE_MEMBER,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
