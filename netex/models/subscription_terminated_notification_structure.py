from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .error_description_structure import ErrorDescriptionStructure
from .extensions_1 import Extensions1
from .participant_ref_structure import ParticipantRefStructure
from .producer_response_structure import ProducerResponseStructure
from .subscription_filter_ref_structure import SubscriptionFilterRefStructure
from .subscription_qualifier_structure import SubscriptionQualifierStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SubscriptionTerminatedNotificationStructure(ProducerResponseStructure):
    """
    Type for Notification to terminate a subscription or subscriptions.

    Attributes:
        subscriber_ref_or_subscription_filter_ref_or_subscription_ref:
        description: Text description providing additional information
            about the reason for the subscription termination.
        extensions:
    """

    subscriber_ref_or_subscription_filter_ref_or_subscription_ref: Sequence[
        ParticipantRefStructure
        | SubscriptionFilterRefStructure
        | SubscriptionQualifierStructure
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
                    "type": SubscriptionQualifierStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
            "min_occurs": 1,
        },
    )
    description: ErrorDescriptionStructure | None = field(
        default=None,
        metadata={
            "name": "Description",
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
