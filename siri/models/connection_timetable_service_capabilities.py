from __future__ import annotations

from dataclasses import dataclass

from siri.models.connection_timetable_service_capabilities_structure import (
    ConnectionTimetableServiceCapabilitiesStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectionTimetableServiceCapabilities(
    ConnectionTimetableServiceCapabilitiesStructure
):
    """
    Capabilities of Connection Timetable Service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
