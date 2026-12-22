from __future__ import annotations

from dataclasses import dataclass

from siri.models.service_capabilities_request_structure import (
    ServiceCapabilitiesRequestStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectionTimetableCapabilitiesRequest(
    ServiceCapabilitiesRequestStructure
):
    """
    Request for information about Connection Timetable Service
    Capabilities.

    Answered with a ConnectionTimetableCapabilitiesResponse.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
