from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_topographic_place_ref_structure_type import (
    NameOfClassTopographicPlaceRefStructureType,
)
from .place_ref_structure import PlaceRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TopographicPlaceRefStructure(PlaceRefStructure):
    name_of_ref_class: NameOfClassTopographicPlaceRefStructureType = field(
        default=NameOfClassTopographicPlaceRefStructureType.TOPOGRAPHIC_PLACE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
