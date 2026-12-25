from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.error_condition_structure import ErrorConditionStructure
from siri.models.extensions_1 import Extensions1
from siri.models.participant_ref_structure import ParticipantRefStructure
from siri.models.producer_response_structure import ProducerResponseStructure
from siri.models.subscription_filter_ref_structure import (
    SubscriptionFilterRefStructure,
)
from siri.models.subscription_ref_structure import SubscriptionRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SubscriptionTerminatedNotificationStructure(ProducerResponseStructure):
    """
    Type for Notification to terminate a subscription or subscriptions.

    :ivar subscriber_ref: Unique identifier of Subscriber - reference to
        a Participant.
    :ivar subscription_filter_ref: Unique identifier of Subscription
        filter to which this subscription is assigned. If there is onlya
        single filter, then can be omitted.
    :ivar subscription_ref: Reference to a service subscription: unique
        within Service and Subscriber.
    :ivar errror_condition: Text description providing additional
        information about the reason for the subscription termination.
    :ivar extensions:
    """

    subscriber_ref: list[ParticipantRefStructure] = field(
        default_factory=list,
        metadata={
            "name": "SubscriberRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "sequence": 1,
        },
    )
    subscription_filter_ref: list[SubscriptionFilterRefStructure] = field(
        default_factory=list,
        metadata={
            "name": "SubscriptionFilterRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "sequence": 1,
        },
    )
    subscription_ref: list[SubscriptionRefStructure] = field(
        default_factory=list,
        metadata={
            "name": "SubscriptionRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
            "sequence": 1,
        },
    )
    errror_condition: ErrorConditionStructure | None = field(
        default=None,
        metadata={
            "name": "ErrrorCondition",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
