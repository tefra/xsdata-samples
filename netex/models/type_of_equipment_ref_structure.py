from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_equipment_ref_structure_type import (
    NameOfClassTypeOfEquipmentRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfEquipmentRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to a TYPE OF EQUIPMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfEquipmentRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfEquipmentRefStructureType = field(
        default=NameOfClassTypeOfEquipmentRefStructureType.TYPE_OF_EQUIPMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
