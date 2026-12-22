from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.point_in_journey_pattern_ref import PointInJourneyPatternRef
from siri.models.target_point import TargetPoint

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ModifiedPointInJourneyPattern:
    """
    :ivar timetabled_point_in_journey_pattern_ref: If attribute
        VisitCount is omitted then there will be no filtering based on
        VisitCount. I.e. if this stop is visited several times in the
        same vehicle journey then all those calls are affected.
    :ivar target_arrival_point: New point to be used for arrival
    :ivar target_departure_point: New point to be used for departure
    """

    timetabled_point_in_journey_pattern_ref: PointInJourneyPatternRef = field(
        metadata={
            "name": "TimetabledPointInJourneyPatternRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    target_arrival_point: TargetPoint | None = field(
        default=None,
        metadata={
            "name": "TargetArrivalPoint",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    target_departure_point: TargetPoint | None = field(
        default=None,
        metadata={
            "name": "TargetDeparturePoint",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
