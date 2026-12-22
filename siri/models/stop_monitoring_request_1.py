from __future__ import annotations

from dataclasses import dataclass

from siri.models.stop_monitoring_request_structure import (
    StopMonitoringRequestStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopMonitoringRequest1(StopMonitoringRequestStructure):
    """
    Request for information about Stop Visits, i.e. arrivals and departures
    at a stop.
    """

    class Meta:
        name = "StopMonitoringRequest"
        namespace = "http://www.siri.org.uk/siri"
