from __future__ import annotations

from dataclasses import dataclass

from siri.models.stop_monitoring_capabilities_response_structure import (
    StopMonitoringCapabilitiesResponseStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopMonitoringCapabilitiesResponse(
    StopMonitoringCapabilitiesResponseStructure
):
    """
    Capabilities for Stop Monitoring Service.

    Answers a StopMonitoringCapabilitiesRequest.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
