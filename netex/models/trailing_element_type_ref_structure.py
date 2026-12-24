from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_trailing_element_type_ref_structure_type import (
    NameOfClassTrailingElementTypeRefStructureType,
)
from .train_element_type_ref_structure import TrainElementTypeRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrailingElementTypeRefStructure(TrainElementTypeRefStructure):
    name_of_ref_class: NameOfClassTrailingElementTypeRefStructureType = field(
        default=NameOfClassTrailingElementTypeRefStructureType.TRAILING_ELEMENT_TYPE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
