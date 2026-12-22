from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.connection_monitoring_request_2 import (
    ConnectionMonitoringRequest2,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class SiriProducerRpcPortGetConnectionMonitoringInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: SiriProducerRpcPortGetConnectionMonitoringInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        get_connection_monitoring: ConnectionMonitoringRequest2 = field(
            metadata={
                "name": "GetConnectionMonitoring",
                "type": "Element",
                "namespace": "http://wsdl.siri.org.uk",
            }
        )
