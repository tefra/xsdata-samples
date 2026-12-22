from __future__ import annotations

from dataclasses import dataclass

from siri.models.service_capabilities_request_structure import (
    ServiceCapabilitiesRequestStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FacilityMonitoringCapabilitiesRequest(
    ServiceCapabilitiesRequestStructure
):
    """
    Request for information about Vehicle Monitoring Service Capabilities.

    Answered with a VehicleMontoringCapabilitiesResponse.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
