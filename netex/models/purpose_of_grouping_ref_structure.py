from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_purpose_of_grouping_ref_structure_type import (
    NameOfClassPurposeOfGroupingRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PurposeOfGroupingRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to a PURPOSE OF GROUPING.

    Attributes:
        name_of_ref_class: Automatic reference class for
            PurposeOfGroupingRefStructure
    """

    name_of_ref_class: NameOfClassPurposeOfGroupingRefStructureType = field(
        default=NameOfClassPurposeOfGroupingRefStructureType.PURPOSE_OF_GROUPING,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
