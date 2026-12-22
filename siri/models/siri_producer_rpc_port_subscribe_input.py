from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.subscription_request_2 import SubscriptionRequest2

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class SiriProducerRpcPortSubscribeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: SiriProducerRpcPortSubscribeInput.Header | None = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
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

    @dataclass(kw_only=True)
    class Header:
        any_element: list[object] = field(
            default_factory=list,
            metadata={
                "type": "Wildcard",
                "namespace": "##any",
            },
        )
