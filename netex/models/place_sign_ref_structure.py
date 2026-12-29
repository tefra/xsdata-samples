from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_place_sign_ref_structure_type import (
    NameOfClassPlaceSignRefStructureType,
)
from .place_equipment_ref_structure import PlaceEquipmentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PlaceSignRefStructure(PlaceEquipmentRefStructure):
    """
    Type for a reference to an PLACE SIGN.

    Attributes:
        name_of_ref_class: Automatic reference class for
            PlaceSignRefStructure
    """

    name_of_ref_class: NameOfClassPlaceSignRefStructureType = field(
        default=NameOfClassPlaceSignRefStructureType.PLACE_SIGN,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
