from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_equipment_position_ref_structure_type import (
    NameOfClassEquipmentPositionRefStructureType,
)
from .place_ref_structure import PlaceRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class EquipmentPositionRefStructure(PlaceRefStructure):
    """
    Type for a reference to an EQUIPMENT POSITION.

    Attributes:
        name_of_ref_class: Automatic reference class for
            EquipmentPositionRefStructure
    """

    name_of_ref_class: NameOfClassEquipmentPositionRefStructureType = field(
        default=NameOfClassEquipmentPositionRefStructureType.EQUIPMENT_POSITION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
