from __future__ import annotations

from dataclasses import dataclass, field

from .access_equipment_ref_structure import AccessEquipmentRefStructure
from .name_of_class_staircase_equipment_ref_structure_type import (
    NameOfClassStaircaseEquipmentRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class StaircaseEquipmentRefStructure(AccessEquipmentRefStructure):
    name_of_ref_class: NameOfClassStaircaseEquipmentRefStructureType = field(
        default=NameOfClassStaircaseEquipmentRefStructureType.STAIRCASE_EQUIPMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
