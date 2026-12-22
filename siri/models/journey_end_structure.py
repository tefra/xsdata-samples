from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from siri.models.point_in_journey_pattern_ref import PointInJourneyPatternRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class JourneyEndStructure:
    """
    :ivar point_in_journey_pattern:
    :ivar aimed_latest_date_time: Latest aimed arrival time at the
        described point
    """

    point_in_journey_pattern: PointInJourneyPatternRef = field(
        metadata={
            "name": "PointInJourneyPattern",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    aimed_latest_date_time: XmlDateTime = field(
        metadata={
            "name": "AimedLatestDateTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
