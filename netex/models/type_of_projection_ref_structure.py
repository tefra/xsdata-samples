from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_projection_ref_structure_type import (
    NameOfClassTypeOfProjectionRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfProjectionRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to a TYPE OF PROJECTION.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfProjectionRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfProjectionRefStructureType = field(
        default=NameOfClassTypeOfProjectionRefStructureType.TYPE_OF_PROJECTION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
