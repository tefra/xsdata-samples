from __future__ import annotations

from dataclasses import dataclass

from siri.models.facility_monitoring_capabilities_response_structure import (
    FacilityMonitoringCapabilitiesResponseStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FacilityMonitoringCapabilitiesResponse(
    FacilityMonitoringCapabilitiesResponseStructure
):
    """
    Capabilities for Vehicle Monitoring Service.

    Answers a VehicleMontoringCapabilitiesRequest.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
