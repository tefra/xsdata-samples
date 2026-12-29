from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_locatable_spot_ref_structure_type import (
    NameOfClassTypeOfLocatableSpotRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfLocatableSpotRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to a TYPE OF LOCATABLE SPOT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfLocatableSpotRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfLocatableSpotRefStructureType = field(
        default=NameOfClassTypeOfLocatableSpotRefStructureType.TYPE_OF_LOCATABLE_SPOT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
