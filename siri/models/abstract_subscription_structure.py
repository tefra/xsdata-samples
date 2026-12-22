from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from siri.models.participant_ref_structure import ParticipantRefStructure
from siri.models.subscription_qualifier_structure import (
    SubscriptionQualifierStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AbstractSubscriptionStructure:
    """
    Type for SIRI Service subscriptions.

    :ivar subscriber_ref: Participant identifier of Subscriber. Normally
        this will be given by context, i.e. be the same as on the
        Subscription Request.
    :ivar subscription_identifier: Identifier to be given to
        Subscription.
    :ivar initial_termination_time: Requested end time for subscription.
    :ivar subscription_renewal: If set to 'true', the subscriber asks
        the data provider for an extension of the InitialTerminationTime
        of the subscription and will therefore continue on the basis of
        the previously transmitted data (e.g. the data provider doesn't
        have to initialize previously updated journeys with a complete
        stop sequence). If SubscriptionRenewal is set to 'false' or the
        flag is omitted (and the default value applies), this request is
        to be treated as a regular subscription and the subscriber
        therefore expects all relevant data required for the
        initialization (or a portion of the data if MoreData is set to
        'true') in the initial ServiceDelivery. (since SIRI 2.1)
    """

    subscriber_ref: ParticipantRefStructure | None = field(
        default=None,
        metadata={
            "name": "SubscriberRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    subscription_identifier: SubscriptionQualifierStructure = field(
        metadata={
            "name": "SubscriptionIdentifier",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    initial_termination_time: XmlDateTime = field(
        metadata={
            "name": "InitialTerminationTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    subscription_renewal: bool | None = field(
        default=None,
        metadata={
            "name": "SubscriptionRenewal",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
