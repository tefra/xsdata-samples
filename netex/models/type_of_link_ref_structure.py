from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_link_ref_structure_type import (
    NameOfClassTypeOfLinkRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfLinkRefStructure(TypeOfValueRefStructure):
    name_of_ref_class: NameOfClassTypeOfLinkRefStructureType = field(
        default=NameOfClassTypeOfLinkRefStructureType.TYPE_OF_LINK,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
