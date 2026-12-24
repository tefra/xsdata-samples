from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_link_sequence_ref_structure_type import (
    NameOfClassTypeOfLinkSequenceRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfLinkSequenceRefStructure(TypeOfValueRefStructure):
    name_of_ref_class: NameOfClassTypeOfLinkSequenceRefStructureType = field(
        default=NameOfClassTypeOfLinkSequenceRefStructureType.TYPE_OF_LINK_SEQUENCE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
