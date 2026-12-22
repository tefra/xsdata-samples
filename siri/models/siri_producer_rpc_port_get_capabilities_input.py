from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.get_capabilities_request import GetCapabilitiesRequest

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class SiriProducerRpcPortGetCapabilitiesInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: SiriProducerRpcPortGetCapabilitiesInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        get_capabilities: GetCapabilitiesRequest = field(
            metadata={
                "name": "GetCapabilities",
                "type": "Element",
                "namespace": "http://wsdl.siri.org.uk",
            }
        )
