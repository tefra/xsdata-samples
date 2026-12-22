from __future__ import annotations

from dataclasses import dataclass

from siri.models.estimated_timetable_service_capabilities_structure import (
    EstimatedTimetableServiceCapabilitiesStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class EstimatedTimetableServiceCapabilities(
    EstimatedTimetableServiceCapabilitiesStructure
):
    """
    Capabilities of Estimated TimetableService.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
