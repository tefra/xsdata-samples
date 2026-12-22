from __future__ import annotations

from dataclasses import dataclass

from siri.models.vehicle_monitoring_service_capabilities_structure import (
    VehicleMonitoringServiceCapabilitiesStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class VehicleMonitoringServiceCapabilities(
    VehicleMonitoringServiceCapabilitiesStructure
):
    """
    Capabilities of Vehicle Monitoring Service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
