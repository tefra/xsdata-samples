from __future__ import annotations

from dataclasses import dataclass

from siri.models.connection_monitoring_service_capabilities_structure import (
    ConnectionMonitoringServiceCapabilitiesStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectionMonitoringServiceCapabilities(
    ConnectionMonitoringServiceCapabilitiesStructure
):
    """
    Capabilities of Connection Monitoring Service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
