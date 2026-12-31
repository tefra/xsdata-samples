from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.point_in_journey_pattern_ref import PointInJourneyPatternRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class PartOfJourneyPatternScopeSelectedCalls:
    """
    :ivar point_in_journey_pattern_ref: If attribute VisitCount is
        omitted then there will be no filtering based on VisitCount.
        I.e. if this stop is visited several times in the same vehicle
        journey then all those calls are affected.
    """

    class Meta:
        global_type = False

    point_in_journey_pattern_ref: list[PointInJourneyPatternRef] = field(
        default_factory=list,
        metadata={
            "name": "PointInJourneyPatternRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
