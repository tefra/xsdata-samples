from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .dynamic_vehicle_meeting_point_assignment_ref import (
    DynamicVehicleMeetingPointAssignmentRef,
)
from .vehicle_meeting_point_assignment import VehicleMeetingPointAssignment
from .vehicle_meeting_point_assignment_ref import (
    VehicleMeetingPointAssignmentRef,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleMeetingPointAssignmentsRelStructure(
    ContainmentAggregationStructure
):
    """
    Type for a list of references to a VEHICLE MEETING POINT ASSIGNMENT.
    """

    class Meta:
        name = "vehicleMeetingPointAssignments_RelStructure"

    dynamic_vehicle_meeting_point_assignment_ref_or_vehicle_meeting_point_assignment_ref_or_vehicle_meeting_point_assignment: Sequence[
        DynamicVehicleMeetingPointAssignmentRef
        | VehicleMeetingPointAssignmentRef
        | VehicleMeetingPointAssignment
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "DynamicVehicleMeetingPointAssignmentRef",
                    "type": DynamicVehicleMeetingPointAssignmentRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "VehicleMeetingPointAssignmentRef",
                    "type": VehicleMeetingPointAssignmentRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "VehicleMeetingPointAssignment",
                    "type": VehicleMeetingPointAssignment,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
