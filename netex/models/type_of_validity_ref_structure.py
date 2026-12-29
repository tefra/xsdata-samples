from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_validity_ref_structure_type import (
    NameOfClassTypeOfValidityRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfValidityRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to a TYPE OF VALIDITY.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfValidityRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfValidityRefStructureType = field(
        default=NameOfClassTypeOfValidityRefStructureType.TYPE_OF_VALIDITY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
