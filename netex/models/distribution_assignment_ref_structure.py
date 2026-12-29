from __future__ import annotations

from dataclasses import dataclass, field

from .assignment_ref_structure import AssignmentRefStructure
from .name_of_class_distribution_assignment_ref_structure_type import (
    NameOfClassDistributionAssignmentRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DistributionAssignmentRefStructure(AssignmentRefStructure):
    """
    Type for Reference to a DISTRIBUTION ASSIGNMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            DistributionAssignmentRefStructure
    """

    name_of_ref_class: NameOfClassDistributionAssignmentRefStructureType = field(
        default=NameOfClassDistributionAssignmentRefStructureType.DISTRIBUTION_ASSIGNMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
