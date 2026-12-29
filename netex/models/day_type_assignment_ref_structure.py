from __future__ import annotations

from dataclasses import dataclass, field

from .assignment_ref_structure import AssignmentRefStructure
from .name_of_class_day_type_assignment_ref_structure_type import (
    NameOfClassDayTypeAssignmentRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DayTypeAssignmentRefStructure(AssignmentRefStructure):
    """
    Type for a reference to a DAY TYPE ASSIGNMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            DayTypeAssignmentRefStructure
    """

    name_of_ref_class: NameOfClassDayTypeAssignmentRefStructureType = field(
        default=NameOfClassDayTypeAssignmentRefStructureType.DAY_TYPE_ASSIGNMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
