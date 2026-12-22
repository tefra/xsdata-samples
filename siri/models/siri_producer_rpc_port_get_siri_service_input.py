from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.siri_service_request import SiriServiceRequest

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class SiriProducerRpcPortGetSiriServiceInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: SiriProducerRpcPortGetSiriServiceInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        get_siri_service: SiriServiceRequest = field(
            metadata={
                "name": "GetSiriService",
                "type": "Element",
                "namespace": "http://wsdl.siri.org.uk",
            }
        )
