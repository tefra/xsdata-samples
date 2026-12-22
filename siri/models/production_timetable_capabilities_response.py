from __future__ import annotations

from dataclasses import dataclass

from siri.models.production_timetable_capabilities_response_structure import (
    ProductionTimetableCapabilitiesResponseStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ProductionTimetableCapabilitiesResponse(
    ProductionTimetableCapabilitiesResponseStructure
):
    """
    Capabilities for ProductionTimetable Service.

    Answers a Answered with a ProductionTimetableCapabilitiesRequest.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
