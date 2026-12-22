from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.capability_not_supported_error import (
    CapabilityNotSupportedError,
)
from siri.models.error_description_structure import ErrorDescriptionStructure
from siri.models.message_ref_structure import MessageRefStructure
from siri.models.other_error import OtherError
from siri.models.participant_ref_structure import ParticipantRefStructure
from siri.models.response_timestamp import ResponseTimestamp
from siri.models.status import Status
from siri.models.subscription_filter_ref_structure import (
    SubscriptionFilterRefStructure,
)
from siri.models.subscription_ref_structure import SubscriptionRefStructure
from siri.models.unknown_subscriber_error import UnknownSubscriberError
from siri.models.unknown_subscription_error import UnknownSubscriptionError

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class TerminationResponseStatusStructure:
    """
    Type for Status of termination response.

    :ivar response_timestamp:
    :ivar request_message_ref: Arbitrary unique reference to the request
        which gave rise to this message.
    :ivar subscriber_ref: Unique identifier of Subscriber - reference to
        a Participant.
    :ivar subscription_filter_ref: Unique identifier of Subscription
        filter to which this subscription is assigned. If there is onlya
        single filter, then can be omitted.
    :ivar subscription_ref: Reference to a service subscription: unique
        within Service and Subscriber.
    :ivar status:
    :ivar error_condition: Description of any error or warning
        condition.
    """

    response_timestamp: ResponseTimestamp | None = field(
        default=None,
        metadata={
            "name": "ResponseTimestamp",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    request_message_ref: MessageRefStructure | None = field(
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
    subscription_ref: SubscriptionRefStructure | None = field(
        default=None,
        metadata={
            "name": "SubscriptionRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    status: Status | None = field(
        default=None,
        metadata={
            "name": "Status",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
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
        :ivar capability_not_supported_error:
        :ivar unknown_subscriber_error:
        :ivar unknown_subscription_error:
        :ivar other_error:
        :ivar description: Text description of error.
        """

        capability_not_supported_error: CapabilityNotSupportedError | None = (
            field(
                default=None,
                metadata={
                    "name": "CapabilityNotSupportedError",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                },
            )
        )
        unknown_subscriber_error: UnknownSubscriberError | None = field(
            default=None,
            metadata={
                "name": "UnknownSubscriberError",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        unknown_subscription_error: UnknownSubscriptionError | None = field(
            default=None,
            metadata={
                "name": "UnknownSubscriptionError",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        other_error: OtherError | None = field(
            default=None,
            metadata={
                "name": "OtherError",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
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
