from __future__ import annotations

from dataclasses import dataclass, field

from .capability_not_supported_error import CapabilityNotSupportedError
from .error_description_structure import ErrorDescriptionStructure
from .message_qualifier_structure import MessageQualifierStructure
from .other_error import OtherError
from .participant_ref_structure import ParticipantRefStructure
from .response_timestamp import ResponseTimestamp
from .status import Status
from .subscription_filter_ref_structure import SubscriptionFilterRefStructure
from .subscription_qualifier_structure import SubscriptionQualifierStructure
from .unknown_subscriber_error import UnknownSubscriberError
from .unknown_subscription_error import UnknownSubscriptionError

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class TerminationResponseStatusStructure:
    """
    Type for Status of termination response.

    Attributes:
        response_timestamp:
        request_message_ref: Arbitrary unique reference to the request
            which gave rise to this message.
        subscriber_ref: Unique identifier of Subscriber - reference to a
            Participant.
        subscription_filter_ref: Unique identifier of Subscription
            filter to which this subscription is assigned. If there is
            onlya single filter, then can be omitted.
        subscription_ref: Reference to a service subscription: unique
            within Service and Subscriber.
        status:
        error_condition: Description of any error or warning condition.
    """

    response_timestamp: ResponseTimestamp | None = field(
        default=None,
        metadata={
            "name": "ResponseTimestamp",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    request_message_ref: MessageQualifierStructure | None = field(
        default=None,
        metadata={
            "name": "RequestMessageRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    subscriber_ref: ParticipantRefStructure | None = field(
        default=None,
        metadata={
            "name": "SubscriberRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    subscription_filter_ref: SubscriptionFilterRefStructure | None = field(
        default=None,
        metadata={
            "name": "SubscriptionFilterRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    subscription_ref: SubscriptionQualifierStructure | None = field(
        default=None,
        metadata={
            "name": "SubscriptionRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    status: Status = field(
        metadata={
            "name": "Status",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    error_condition: (
        TerminationResponseStatusStructure.ErrorCondition | None
    ) = field(
        default=None,
        metadata={
            "name": "ErrorCondition",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

    @dataclass(kw_only=True)
    class ErrorCondition:
        """
        Attributes:
            choice:
            description: Text description of error.
        """

        choice: (
            CapabilityNotSupportedError
            | UnknownSubscriberError
            | UnknownSubscriptionError
            | OtherError
        ) = field(
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "CapabilityNotSupportedError",
                        "type": CapabilityNotSupportedError,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "UnknownSubscriberError",
                        "type": UnknownSubscriberError,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "UnknownSubscriptionError",
                        "type": UnknownSubscriptionError,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "OtherError",
                        "type": OtherError,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                ),
            }
        )
        description: ErrorDescriptionStructure | None = field(
            default=None,
            metadata={
                "name": "Description",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
