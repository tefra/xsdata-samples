from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.check_status_request_2 import CheckStatusRequest2

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class SiriProducerRpcPortCheckStatusInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: SiriProducerRpcPortCheckStatusInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        check_status: CheckStatusRequest2 = field(
            metadata={
                "name": "CheckStatus",
                "type": "Element",
                "namespace": "http://wsdl.siri.org.uk",
            }
        )
