from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.subscription_request_2 import SubscriptionRequest2

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class SiriProducerRpcPortSubscribeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: SiriProducerRpcPortSubscribeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        subscribe: SubscriptionRequest2 = field(
            metadata={
                "name": "Subscribe",
                "type": "Element",
                "namespace": "http://wsdl.siri.org.uk",
            }
        )
