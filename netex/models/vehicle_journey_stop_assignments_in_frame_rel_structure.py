from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .vehicle_journey_stop_assignment import VehicleJourneyStopAssignment

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleJourneyStopAssignmentsInFrameRelStructure(
    ContainmentAggregationStructure
):
    """
    Type for containment in frame of VEHICLE JOURNEY STOP ASSIGNMENTs.

    Attributes:
        vehicle_journey_stop_assignment: The allocation of a SCHEDULED
            STOP POINT (i.e. a SCHEDULED STOP POINT of a SERVICE PATTERN
            or JOURNEY PATTERN) to a specific STOP PLACE or QUAY, for
            either a Passenger JOURNEY or VEHICLE SERVICE.
    """

    class Meta:
        name = "vehicleJourneyStopAssignmentsInFrame_RelStructure"

    vehicle_journey_stop_assignment: Sequence[VehicleJourneyStopAssignment] = (
        field(
            default_factory=list,
            metadata={
                "name": "VehicleJourneyStopAssignment",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
                "min_occurs": 1,
            },
        )
    )
