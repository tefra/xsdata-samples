from __future__ import annotations

from dataclasses import dataclass

from siri.models.vehicle_monitoring_capabilities_response_structure import (
    VehicleMonitoringCapabilitiesResponseStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class VehicleMonitoringCapabilitiesResponse(
    VehicleMonitoringCapabilitiesResponseStructure
):
    """
    Capabilities for Vehicle Monitoring Service.

    Answers a VehicleMontoringCapabilitiesRequest.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
