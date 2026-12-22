from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.stop_points_discovery_request import (
    StopPointsDiscoveryRequest,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class SiriProducerRpcPortStopPointsDiscoveryInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: SiriProducerRpcPortStopPointsDiscoveryInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        stop_points_discovery: StopPointsDiscoveryRequest = field(
            metadata={
                "name": "StopPointsDiscovery",
                "type": "Element",
                "namespace": "http://wsdl.siri.org.uk",
            }
        )
