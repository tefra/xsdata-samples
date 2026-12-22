from __future__ import annotations

from dataclasses import dataclass

from siri.models.subscription_request_structure import (
    SubscriptionRequestStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SubscriptionRequest1(SubscriptionRequestStructure):
    """
    Request from Subscriber to Producer for a subscription.

    Answered with a SubscriptionResponse.
    """

    class Meta:
        name = "SubscriptionRequest"
        namespace = "http://www.siri.org.uk/siri"
