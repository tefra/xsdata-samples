from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_addressable_place_ref_structure_type import (
    NameOfClassAddressablePlaceRefStructureType,
)
from .place_ref_structure import PlaceRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AddressablePlaceRefStructure(PlaceRefStructure):
    """
    Type for a reference to an ADDRESSED PLACE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            AddressablePlaceRefStructure
    """

    name_of_ref_class: NameOfClassAddressablePlaceRefStructureType = field(
        default=NameOfClassAddressablePlaceRefStructureType.ADDRESSABLE_PLACE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
