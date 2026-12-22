from __future__ import annotations

from dataclasses import dataclass

from siri.models.stop_timetable_service_capabilities_structure import (
    StopTimetableServiceCapabilitiesStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopTimetableServiceCapabilities(
    StopTimetableServiceCapabilitiesStructure
):
    """
    Capabilities of Stop Timetable Service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
