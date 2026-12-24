from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_tractive_element_type_ref_structure_type import (
    NameOfClassTractiveElementTypeRefStructureType,
)
from .train_element_type_ref_structure import TrainElementTypeRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TractiveElementTypeRefStructure(TrainElementTypeRefStructure):
    name_of_ref_class: NameOfClassTractiveElementTypeRefStructureType = field(
        default=NameOfClassTractiveElementTypeRefStructureType.TRACTIVE_ELEMENT_TYPE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
