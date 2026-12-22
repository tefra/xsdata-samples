from __future__ import annotations

from dataclasses import dataclass

from siri.models.connection_monitoring_request_structure import (
    ConnectionMonitoringRequestStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectionMonitoringRequest1(ConnectionMonitoringRequestStructure):
    """
    Request for information about changes to connections at a stop for
    Connection Monitoring service.
    """

    class Meta:
        name = "ConnectionMonitoringRequest"
        namespace = "http://www.siri.org.uk/siri"
