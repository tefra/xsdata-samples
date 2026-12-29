from __future__ import annotations

from dataclasses import dataclass, field

from .access_equipment_ref_structure import AccessEquipmentRefStructure
from .name_of_class_entrance_equipment_ref_structure_type import (
    NameOfClassEntranceEquipmentRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class EntranceEquipmentRefStructure(AccessEquipmentRefStructure):
    """
    Type for a reference to an ENTRANCE EQUIPMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            EntranceEquipmentRefStructure
    """

    name_of_ref_class: NameOfClassEntranceEquipmentRefStructureType = field(
        default=NameOfClassEntranceEquipmentRefStructureType.ENTRANCE_EQUIPMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
