from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_codespace_assignment_ref_structure_type import (
    NameOfClassTypeOfCodespaceAssignmentRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfCodespaceAssignmentRefStructure(TypeOfValueRefStructure):
    """
    Type for Reference to an CODESPACE ASSIGNMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfCodespaceAssignmentRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfCodespaceAssignmentRefStructureType = field(
        default=NameOfClassTypeOfCodespaceAssignmentRefStructureType.TYPE_OF_CODESPACE_ASSIGNMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
