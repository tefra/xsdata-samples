from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_place_ref_structure_type import (
    NameOfClassTypeOfPlaceRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfPlaceRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to a TYPE OF PLACE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfPlaceRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfPlaceRefStructureType = field(
        default=NameOfClassTypeOfPlaceRefStructureType.TYPE_OF_PLACE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
