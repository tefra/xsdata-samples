from __future__ import annotations

from dataclasses import dataclass

from siri.models.connection_timetable_capabilities_response_structure import (
    ConnectionTimetableCapabilitiesResponseStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectionTimetableCapabilitiesResponse(
    ConnectionTimetableCapabilitiesResponseStructure
):
    """
    Capabilities for Connection Timetable Service.

    Answers a ConnectionTimetableCapabilitiesRequest.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
