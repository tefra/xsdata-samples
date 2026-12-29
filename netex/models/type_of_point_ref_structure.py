from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_point_ref_structure_type import (
    NameOfClassTypeOfPointRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfPointRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to a TYPE OF POINT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfPointRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfPointRefStructureType = field(
        default=NameOfClassTypeOfPointRefStructureType.TYPE_OF_POINT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
