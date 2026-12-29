from __future__ import annotations

from dataclasses import dataclass, field

from .request_structure import RequestStructure
from .subscription_context_structure import SubscriptionContextStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AbstractSubscriptionRequestStructure(RequestStructure):
    """
    Type for COmmon Subscription Request.

    Attributes:
        consumer_address: Address to which data is to be sent, if
            different from Address. This may also be determined from
            RequestorRef and preconfigured data.
        subscription_filter_identifier: Reference to a Subscription
            Filter with which this subscription is to be aggregated for
            purposes of notification and delivery. If absent, use the
            default filter. If present, use any existing filter with
            that identifier, if none found, create a new one. Optional
            SIRI feature.
        subscription_context: General values that apply to subscription.
            Usually set by configuration.
    """

    consumer_address: str | None = field(
        default=None,
        metadata={
            "name": "ConsumerAddress",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    subscription_filter_identifier: str | None = field(
        default=None,
        metadata={
            "name": "SubscriptionFilterIdentifier",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    subscription_context: SubscriptionContextStructure | None = field(
        default=None,
        metadata={
            "name": "SubscriptionContext",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
