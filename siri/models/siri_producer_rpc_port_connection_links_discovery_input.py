from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.connection_links_discovery_request import (
    ConnectionLinksDiscoveryRequest,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class SiriProducerRpcPortConnectionLinksDiscoveryInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: SiriProducerRpcPortConnectionLinksDiscoveryInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        connection_links_discovery: ConnectionLinksDiscoveryRequest = field(
            metadata={
                "name": "ConnectionLinksDiscovery",
                "type": "Element",
                "namespace": "http://wsdl.siri.org.uk",
            }
        )
