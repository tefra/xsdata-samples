from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.stop_monitoring_request_2 import StopMonitoringRequest2

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class SiriProducerRpcPortGetStopMonitoringInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: SiriProducerRpcPortGetStopMonitoringInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        get_stop_monitoring: StopMonitoringRequest2 = field(
            metadata={
                "name": "GetStopMonitoring",
                "type": "Element",
                "namespace": "http://wsdl.siri.org.uk",
            }
        )
