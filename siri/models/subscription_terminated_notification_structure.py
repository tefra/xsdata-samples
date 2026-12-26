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

    :ivar subscriber_ref_or_subscription_filter_ref_or_subscription_ref:
    :ivar errror_condition: Text description providing additional
        information about the reason for the subscription termination.
    :ivar extensions:
    """

    subscriber_ref_or_subscription_filter_ref_or_subscription_ref: list[
        ParticipantRefStructure
        | SubscriptionFilterRefStructure
        | SubscriptionRefStructure
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "SubscriberRef",
                    "type": ParticipantRefStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "SubscriptionFilterRef",
                    "type": SubscriptionFilterRefStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "SubscriptionRef",
                    "type": SubscriptionRefStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
            "min_occurs": 1,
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
