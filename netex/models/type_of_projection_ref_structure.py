from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_projection_ref_structure_type import (
    NameOfClassTypeOfProjectionRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfProjectionRefStructure(TypeOfValueRefStructure):
    name_of_ref_class: NameOfClassTypeOfProjectionRefStructureType = field(
        default=NameOfClassTypeOfProjectionRefStructureType.TYPE_OF_PROJECTION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
