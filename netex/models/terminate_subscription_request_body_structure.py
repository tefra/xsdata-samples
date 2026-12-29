from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .empty_type_1 import EmptyType1
from .participant_ref_structure import ParticipantRefStructure
from .subscription_qualifier_structure import SubscriptionQualifierStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class TerminateSubscriptionRequestBodyStructure:
    """
    Type for Body of Terminate Subscription Request content.

    Used in WSDL.

    Attributes:
        subscriber_ref: Participant identifier of Subscriber.
            Subscription ref will be unique within this.
        all_or_subscription_ref:
    """

    subscriber_ref: ParticipantRefStructure | None = field(
        default=None,
        metadata={
            "name": "SubscriberRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    all_or_subscription_ref: Sequence[
        EmptyType1 | SubscriptionQualifierStructure
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "All",
                    "type": EmptyType1,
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
