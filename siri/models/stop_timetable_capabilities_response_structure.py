from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_service_capabilities_response_structure import (
    AbstractServiceCapabilitiesResponseStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.stop_timetable_permissions import StopTimetablePermissions
from siri.models.stop_timetable_service_capabilities import (
    StopTimetableServiceCapabilities,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopTimetableCapabilitiesResponseStructure(
    AbstractServiceCapabilitiesResponseStructure
):
    """
    Type for Delivery for Stop Timetable Service.

    :ivar stop_timetable_service_capabilities:
    :ivar stop_timetable_permissions:
    :ivar extensions:
    :ivar version: Version number of response. Fixed
    """

    stop_timetable_service_capabilities: (
        StopTimetableServiceCapabilities | None
    ) = field(
        default=None,
        metadata={
            "name": "StopTimetableServiceCapabilities",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_timetable_permissions: StopTimetablePermissions | None = field(
        default=None,
        metadata={
            "name": "StopTimetablePermissions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    version: str = field(
        default="2.3",
        metadata={
            "type": "Attribute",
        },
    )
