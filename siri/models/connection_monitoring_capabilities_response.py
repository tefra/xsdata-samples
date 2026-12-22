from __future__ import annotations

from dataclasses import dataclass

from siri.models.connection_monitoring_capabilities_response_structure import (
    ConnectionMonitoringCapabilitiesResponseStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectionMonitoringCapabilitiesResponse(
    ConnectionMonitoringCapabilitiesResponseStructure
):
    """
    Capabilities for Connection Monitoring Service.

    Answers a ConnectionMontoringCapabilitiesRequest.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
