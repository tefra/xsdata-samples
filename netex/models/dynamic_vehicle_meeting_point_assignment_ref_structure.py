from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_dynamic_vehicle_meeting_point_assignment_ref_structure_type import (
    NameOfClassDynamicVehicleMeetingPointAssignmentRefStructureType,
)
from .vehicle_meeting_point_assignment_ref_structure import (
    VehicleMeetingPointAssignmentRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DynamicVehicleMeetingPointAssignmentRefStructure(
    VehicleMeetingPointAssignmentRefStructure
):
    """
    Type for a reference to a DYNAMIC VEHICLE MEETING POINT ASSIGNMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            DynamicVehicleMeetingPointAssignmentRefStructure
    """

    name_of_ref_class: NameOfClassDynamicVehicleMeetingPointAssignmentRefStructureType = field(
        default=NameOfClassDynamicVehicleMeetingPointAssignmentRefStructureType.DYNAMIC_VEHICLE_MEETING_POINT_ASSIGNMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
