from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from siri.models.point_in_journey_pattern_ref import PointInJourneyPatternRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class JourneyStartStructure:
    """
    :ivar point_in_journey_pattern:
    :ivar aimed_departure_date_time: Aimed departure time from the
        described point
    """

    point_in_journey_pattern: PointInJourneyPatternRef = field(
        metadata={
            "name": "PointInJourneyPattern",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    aimed_departure_date_time: XmlDateTime = field(
        metadata={
            "name": "AimedDepartureDateTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
