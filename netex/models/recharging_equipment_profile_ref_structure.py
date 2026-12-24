from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_recharging_equipment_profile_ref_structure_type import (
    NameOfClassRechargingEquipmentProfileRefStructureType,
)
from .vehicle_equipment_profile_ref_structure import (
    VehicleEquipmentProfileRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RechargingEquipmentProfileRefStructure(
    VehicleEquipmentProfileRefStructure
):
    name_of_ref_class: NameOfClassRechargingEquipmentProfileRefStructureType = field(
        default=NameOfClassRechargingEquipmentProfileRefStructureType.RECHARGING_EQUIPMENT_PROFILE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
