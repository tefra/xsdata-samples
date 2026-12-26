from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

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
    :ivar
        target_point_or_target_arrival_point_or_target_departure_point:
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
    target_point_or_target_arrival_point_or_target_departure_point: list[
        StopPointAllocation.TargetPoint
        | StopPointAllocation.TargetArrivalPoint
        | StopPointAllocation.TargetDeparturePoint
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "TargetPoint",
                    "type": ForwardRef("StopPointAllocation.TargetPoint"),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "TargetArrivalPoint",
                    "type": ForwardRef(
                        "StopPointAllocation.TargetArrivalPoint"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "TargetDeparturePoint",
                    "type": ForwardRef(
                        "StopPointAllocation.TargetDeparturePoint"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
            "min_occurs": 1,
            "max_occurs": 2,
        },
    )

    @dataclass(kw_only=True)
    class TargetPoint(AllocatedStopPoint):
        pass

    @dataclass(kw_only=True)
    class TargetArrivalPoint(AllocatedStopPoint):
        pass

    @dataclass(kw_only=True)
    class TargetDeparturePoint(AllocatedStopPoint):
        pass
