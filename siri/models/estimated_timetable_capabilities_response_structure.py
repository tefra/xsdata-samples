from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_service_capabilities_response_structure import (
    AbstractServiceCapabilitiesResponseStructure,
)
from siri.models.estimated_timetable_permissions import (
    EstimatedTimetablePermissions,
)
from siri.models.estimated_timetable_service_capabilities import (
    EstimatedTimetableServiceCapabilities,
)
from siri.models.extensions_1 import Extensions1

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class EstimatedTimetableCapabilitiesResponseStructure(
    AbstractServiceCapabilitiesResponseStructure
):
    """
    Type for Delivery for Estimated Timetable Capability.
    """

    estimated_timetable_service_capabilities: (
        EstimatedTimetableServiceCapabilities | None
    ) = field(
        default=None,
        metadata={
            "name": "EstimatedTimetableServiceCapabilities",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    estimated_timetable_permissions: EstimatedTimetablePermissions | None = (
        field(
            default=None,
            metadata={
                "name": "EstimatedTimetablePermissions",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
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
