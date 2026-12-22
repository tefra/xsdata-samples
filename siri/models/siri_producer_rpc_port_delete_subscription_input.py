from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.delete_subscription_request import DeleteSubscriptionRequest

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class SiriProducerRpcPortDeleteSubscriptionInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: SiriProducerRpcPortDeleteSubscriptionInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        delete_subscription: DeleteSubscriptionRequest = field(
            metadata={
                "name": "DeleteSubscription",
                "type": "Element",
                "namespace": "http://wsdl.siri.org.uk",
            }
        )
