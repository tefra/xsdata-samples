from __future__ import annotations

from dataclasses import dataclass, field

from .equipment_ref_structure import EquipmentRefStructure
from .name_of_class_refuelling_equipment_ref_structure_type import (
    NameOfClassRefuellingEquipmentRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RefuellingEquipmentRefStructure(EquipmentRefStructure):
    """
    Type for a reference to an REFUELLING EQUIPMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            RefuellingEquipmentRefStructure
    """

    name_of_ref_class: NameOfClassRefuellingEquipmentRefStructureType = field(
        default=NameOfClassRefuellingEquipmentRefStructureType.REFUELLING_EQUIPMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
