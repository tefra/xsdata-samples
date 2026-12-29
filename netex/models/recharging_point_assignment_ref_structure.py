from __future__ import annotations

from dataclasses import dataclass, field

from .assignment_ref_structure import AssignmentRefStructure
from .name_of_class_recharging_point_assignment_ref_structure_type import (
    NameOfClassRechargingPointAssignmentRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RechargingPointAssignmentRefStructure(AssignmentRefStructure):
    """
    Type for reference to a RECHARGING POINT ASSIGNMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            RechargingPointAssignmentRefStructure
    """

    name_of_ref_class: NameOfClassRechargingPointAssignmentRefStructureType = field(
        default=NameOfClassRechargingPointAssignmentRefStructureType.RECHARGING_POINT_ASSIGNMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
