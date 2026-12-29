from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_access_right_assignment_ref_structure_type import (
    NameOfClassTypeOfAccessRightAssignmentRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfAccessRightAssignmentRefStructure(TypeOfValueRefStructure):
    """
    Type for Reference to a TYPE OF ACCESS RIGHT ASSIGNMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfAccessRightAssignmentRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfAccessRightAssignmentRefStructureType = field(
        default=NameOfClassTypeOfAccessRightAssignmentRefStructureType.TYPE_OF_ACCESS_RIGHT_ASSIGNMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
