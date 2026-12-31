from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.point_in_journey_pattern_ref import PointInJourneyPatternRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class PartOfJourneyPatternScopeCallsBetweenPoints:
    """
    :ivar from_point_in_journey_pattern_ref: The first call at this
        point is assumed.
    :ivar to_point_in_journey_pattern_ref: The last call at this point
        is assumed.
    """

    class Meta:
        global_type = False

    from_point_in_journey_pattern_ref: PointInJourneyPatternRef = field(
        metadata={
            "name": "FromPointInJourneyPatternRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    to_point_in_journey_pattern_ref: PointInJourneyPatternRef = field(
        metadata={
            "name": "ToPointInJourneyPatternRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
