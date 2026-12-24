from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_access_space_ref_structure_type import (
    NameOfClassAccessSpaceRefStructureType,
)
from .stop_place_space_ref_structure import StopPlaceSpaceRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AccessSpaceRefStructure(StopPlaceSpaceRefStructure):
    name_of_ref_class: NameOfClassAccessSpaceRefStructureType = field(
        default=NameOfClassAccessSpaceRefStructureType.ACCESS_SPACE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
