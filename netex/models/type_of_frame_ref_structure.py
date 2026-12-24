from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_frame_ref_structure_type import (
    NameOfClassTypeOfFrameRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfFrameRefStructure(TypeOfValueRefStructure):
    name_of_ref_class: NameOfClassTypeOfFrameRefStructureType = field(
        default=NameOfClassTypeOfFrameRefStructureType.TYPE_OF_FRAME,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
