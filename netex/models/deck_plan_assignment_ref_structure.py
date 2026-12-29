from __future__ import annotations

from dataclasses import dataclass, field

from .assignment_ref_structure import AssignmentRefStructure
from .name_of_class_deck_plan_assignment_ref_structure_type import (
    NameOfClassDeckPlanAssignmentRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckPlanAssignmentRefStructure(AssignmentRefStructure):
    """
    Type for a reference to a DECK PLAN ASSIGNMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            DeckPlanAssignmentRefStructure
    """

    name_of_ref_class: NameOfClassDeckPlanAssignmentRefStructureType = field(
        default=NameOfClassDeckPlanAssignmentRefStructureType.DECK_PLAN_ASSIGNMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
