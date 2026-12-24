from __future__ import annotations

from dataclasses import dataclass

from aixm.models.direct_flight_segment_type import DirectFlightSegmentType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class DirectFlightSegment(DirectFlightSegmentType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
