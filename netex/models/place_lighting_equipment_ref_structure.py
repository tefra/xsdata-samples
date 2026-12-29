from __future__ import annotations

from dataclasses import dataclass, field

from .access_equipment_ref_structure import AccessEquipmentRefStructure
from .name_of_class_access_equipment_ref_structure_type import (
    NameOfClassAccessEquipmentRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PlaceLightingEquipmentRefStructure(AccessEquipmentRefStructure):
    """
    Type for a reference to an PLACE LIGHTING EQUIPMENT.

    Attributes:
        name_of_ref_class: Name of Class of the referenced entity.
            Allows reflection. Fixed for each entity type.
    """

    name_of_ref_class: NameOfClassAccessEquipmentRefStructureType = field(
        default=NameOfClassAccessEquipmentRefStructureType.PLACE_LIGHTING,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
