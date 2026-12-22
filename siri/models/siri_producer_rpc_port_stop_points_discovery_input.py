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

    header: SiriProducerRpcPortStopPointsDiscoveryInput.Header | None = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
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

    @dataclass(kw_only=True)
    class Header:
        any_element: list[object] = field(
            default_factory=list,
            metadata={
                "type": "Wildcard",
                "namespace": "##any",
            },
        )
