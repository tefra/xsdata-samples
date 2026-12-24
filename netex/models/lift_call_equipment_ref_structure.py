from __future__ import annotations

from dataclasses import dataclass, field

from .access_equipment_ref_structure import AccessEquipmentRefStructure
from .name_of_class_access_equipment_ref_structure_type import (
    NameOfClassAccessEquipmentRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LiftCallEquipmentRefStructure(AccessEquipmentRefStructure):
    name_of_ref_class: NameOfClassAccessEquipmentRefStructureType = field(
        default=NameOfClassAccessEquipmentRefStructureType.LIFT_CALL_EQUIPMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
