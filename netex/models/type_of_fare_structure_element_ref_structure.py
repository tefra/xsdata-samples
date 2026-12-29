from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_fare_structure_element_ref_structure_type import (
    NameOfClassTypeOfFareStructureElementRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfFareStructureElementRefStructure(TypeOfValueRefStructure):
    """
    Type for a TYPE OF TARIFF.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfFareStructureElementRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfFareStructureElementRefStructureType = field(
        default=NameOfClassTypeOfFareStructureElementRefStructureType.TYPE_OF_FARE_STRUCTURE_ELEMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
