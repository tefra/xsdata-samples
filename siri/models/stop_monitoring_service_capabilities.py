from __future__ import annotations

from dataclasses import dataclass

from siri.models.stop_monitoring_service_capabilities_structure import (
    StopMonitoringServiceCapabilitiesStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopMonitoringServiceCapabilities(
    StopMonitoringServiceCapabilitiesStructure
):
    """
    Capabilities of StopMonitoring Service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
