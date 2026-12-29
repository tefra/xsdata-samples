from __future__ import annotations

from dataclasses import dataclass, field

from .authenticated_request_structure import AuthenticatedRequestStructure
from .message_qualifier_structure import MessageQualifierStructure
from .participant_ref_structure import ParticipantRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConsumerRequestEndpointStructure(AuthenticatedRequestStructure):
    """
    Type for Unique reference to this request, created by Consumer.

    May be used to reference the request in subsequent interactions. Used
    by WSDL.

    Attributes:
        address: Address to which response is to be sent. This may also
            be determined from RequestorRef and preconfigured data.
        consumer_ref: Unique identifier of Consumer - a Participant
            reference.
        message_identifier: Arbitrary unique reference to this message.
            Some systems may use just timestamp for this.
        delegator_address: Address of original Consumer, i.e. requesting
            system to which delegating response is to be returned. +SIRI
            2.0
        delegator_ref: Identifier of delegating system that originated
            message. +SIRI 2.0
    """

    address: str | None = field(
        default=None,
        metadata={
            "name": "Address",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    consumer_ref: ParticipantRefStructure | None = field(
        default=None,
        metadata={
            "name": "ConsumerRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    message_identifier: MessageQualifierStructure | None = field(
        default=None,
        metadata={
            "name": "MessageIdentifier",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    delegator_address: str | None = field(
        default=None,
        metadata={
            "name": "DelegatorAddress",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    delegator_ref: ParticipantRefStructure | None = field(
        default=None,
        metadata={
            "name": "DelegatorRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
