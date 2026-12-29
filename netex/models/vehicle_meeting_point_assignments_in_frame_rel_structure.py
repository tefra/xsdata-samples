from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .vehicle_meeting_point_assignment import VehicleMeetingPointAssignment

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleMeetingPointAssignmentsInFrameRelStructure(
    ContainmentAggregationStructure
):
    """
    Type for a list of references to a VEHICLE MEETING POINT ASSIGNMENT.
    """

    class Meta:
        name = "vehicleMeetingPointAssignmentsInFrame_RelStructure"

    vehicle_meeting_point_assignment: Sequence[
        VehicleMeetingPointAssignment
    ] = field(
        default_factory=list,
        metadata={
            "name": "VehicleMeetingPointAssignment",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
