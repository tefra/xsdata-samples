from __future__ import annotations

from dataclasses import dataclass

from siri.models.production_timetable_service_capabilities_structure import (
    ProductionTimetableServiceCapabilitiesStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ProductionTimetableServiceCapabilities(
    ProductionTimetableServiceCapabilitiesStructure
):
    """
    Capabilities of ProductionTimetableService.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
