from __future__ import annotations

from dataclasses import dataclass

from siri.models.stop_timetable_capabilities_response_structure import (
    StopTimetableCapabilitiesResponseStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopTimetableCapabilitiesResponse(
    StopTimetableCapabilitiesResponseStructure
):
    """
    Delivery for Stop Timetable Service.

    Answers a StopTimetableCapabilitiesRequest.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
