from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_equipment_place_ref_structure_type import (
    NameOfClassEquipmentPlaceRefStructureType,
)
from .place_ref_structure import PlaceRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class EquipmentPlaceRefStructure(PlaceRefStructure):
    name_of_ref_class: NameOfClassEquipmentPlaceRefStructureType = field(
        default=NameOfClassEquipmentPlaceRefStructureType.EQUIPMENT_PLACE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
