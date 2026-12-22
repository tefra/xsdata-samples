from __future__ import annotations

from dataclasses import dataclass

from siri.models.estimated_timetable_capabilities_response_structure import (
    EstimatedTimetableCapabilitiesResponseStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class EstimatedTimetableCapabilitiesResponse(
    EstimatedTimetableCapabilitiesResponseStructure
):
    """
    Capabilities for Estimated Timetable Service.

    Answers a EstimatedTimetableCapabilitiesRequest.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
