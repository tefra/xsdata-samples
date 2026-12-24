from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_purpose_of_grouping_ref_structure_type import (
    NameOfClassPurposeOfGroupingRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PurposeOfGroupingRefStructure(TypeOfValueRefStructure):
    name_of_ref_class: NameOfClassPurposeOfGroupingRefStructureType = field(
        default=NameOfClassPurposeOfGroupingRefStructureType.PURPOSE_OF_GROUPING,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
