from __future__ import annotations

from dataclasses import dataclass, field

from .assignment_ref_structure import AssignmentRefStructure
from .name_of_class_display_assignment_ref_structure_type import (
    NameOfClassDisplayAssignmentRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DisplayAssignmentRefStructure(AssignmentRefStructure):
    """
    Type for a reference to a DISPLAY ASSIGNMENT.

    Attributes:
        order: Relative oOrder of ASSIGNMENT.
        name_of_ref_class: Automatic reference class for
            DisplayAssignmentRefStructure
    """

    order: int = field(
        default=1,
        metadata={
            "type": "Attribute",
        },
    )
    name_of_ref_class: NameOfClassDisplayAssignmentRefStructureType = field(
        default=NameOfClassDisplayAssignmentRefStructureType.DISPLAY_ASSIGNMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
