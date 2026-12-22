from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.allocated_stop_point import AllocatedStopPoint
from siri.models.framed_vehicle_journey_ref_structure import (
    FramedVehicleJourneyRefStructure,
)
from siri.models.point_in_journey_pattern_ref import PointInJourneyPatternRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopPointAllocation:
    """
    :ivar dated_vehicle_journey_ref:
    :ivar point: If attribute VisitCount is omitted then VisitCount = 1
        is assumed.
    :ivar target_point:
    :ivar target_arrival_point:
    :ivar target_departure_point:
    """

    dated_vehicle_journey_ref: FramedVehicleJourneyRefStructure = field(
        metadata={
            "name": "DatedVehicleJourneyRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    point: PointInJourneyPatternRef = field(
        metadata={
            "name": "Point",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    target_point: AllocatedStopPoint | None = field(
        default=None,
        metadata={
            "name": "TargetPoint",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    target_arrival_point: AllocatedStopPoint | None = field(
        default=None,
        metadata={
            "name": "TargetArrivalPoint",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    target_departure_point: AllocatedStopPoint | None = field(
        default=None,
        metadata={
            "name": "TargetDeparturePoint",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
