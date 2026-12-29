from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_dynamic_stop_assignment_ref_structure_type import (
    NameOfClassDynamicStopAssignmentRefStructureType,
)
from .vehicle_journey_stop_assignment_ref_structure import (
    VehicleJourneyStopAssignmentRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DynamicStopAssignmentRefStructure(
    VehicleJourneyStopAssignmentRefStructure
):
    """
    Type for a reference to a DYNAMIC STOP ASSIGNMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            DynamicStopAssignmentRefStructure
    """

    name_of_ref_class: NameOfClassDynamicStopAssignmentRefStructureType = field(
        default=NameOfClassDynamicStopAssignmentRefStructureType.DYNAMIC_STOP_ASSIGNMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
