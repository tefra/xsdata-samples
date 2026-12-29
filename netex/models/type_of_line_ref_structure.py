from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_line_ref_structure_type import (
    NameOfClassTypeOfLineRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfLineRefStructure(TypeOfValueRefStructure):
    """
    Type for a TYPE OF LINE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfLineRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfLineRefStructureType = field(
        default=NameOfClassTypeOfLineRefStructureType.TYPE_OF_LINE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
