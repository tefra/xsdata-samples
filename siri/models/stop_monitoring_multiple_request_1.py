from __future__ import annotations

from dataclasses import dataclass

from siri.models.stop_monitoring_multiple_request_structure import (
    StopMonitoringMultipleRequestStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopMonitoringMultipleRequest1(StopMonitoringMultipleRequestStructure):
    """
    Request for information about Stop Visits, i.e. arrivals and departures
    at multiple stops stop.

    SIRI 1.3.
    """

    class Meta:
        name = "StopMonitoringMultipleRequest"
        namespace = "http://www.siri.org.uk/siri"
