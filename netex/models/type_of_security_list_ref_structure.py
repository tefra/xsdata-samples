from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_security_list_ref_structure_type import (
    NameOfClassTypeOfSecurityListRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfSecurityListRefStructure(TypeOfValueRefStructure):
    """
    Type for Reference to a TYPE OF SECURITY LIST.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfSecurityListRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfSecurityListRefStructureType = field(
        default=NameOfClassTypeOfSecurityListRefStructureType.TYPE_OF_SECURITY_LIST,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
