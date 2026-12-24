from __future__ import annotations

from dataclasses import dataclass, field

from .locatable_spot_ref_structure import LocatableSpotRefStructure
from .name_of_class_luggage_spot_ref_structure_type import (
    NameOfClassLuggageSpotRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LuggageSpotRefStructure(LocatableSpotRefStructure):
    name_of_ref_class: NameOfClassLuggageSpotRefStructureType = field(
        default=NameOfClassLuggageSpotRefStructureType.LUGGAGE_SPOT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
