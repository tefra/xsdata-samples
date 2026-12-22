from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.message_qualifier_structure import MessageQualifierStructure
from siri.models.participant_ref_structure import ParticipantRefStructure
from siri.models.request_timestamp import RequestTimestamp
from siri.models.requestor_ref import RequestorRef
from siri.models.service_request_context_structure import (
    ServiceRequestContextStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ContextualisedRequestStructure:
    """
    Type for General SIRI Request.

    :ivar service_request_context: General request properties -
        typically configured rather than repeated on request.
    :ivar request_timestamp:
    :ivar account_id: Account Identifier. May be used to attribute
        requests to a particular application provider and authentication
        key. The account may be common to all users of an application,
        or to an individual user. Note that to identify an individual
        user the RequestorRef can be used with an anonymised token.
        (since SIRI 2.0)
    :ivar account_key: Authentication key for request. May be used to
        authenticate requests from a particular account. (since SIRI
        2.0)
    :ivar address: Address to which response is to be sent. This may
        also be determined from RequestorRef and preconfigured data.
    :ivar requestor_ref:
    :ivar message_identifier: Arbitrary unique identifier that can be
        used to reference this message in subsequent interactions.
    :ivar delegator_address: Address of original Consumer, i.e.
        requesting system to which delegating response is to be
        returned. (since SIRI 2.0)
    :ivar delegator_ref: Identifier of delegating system that originated
        message. (since SIRI 2.0)
    """

    service_request_context: ServiceRequestContextStructure | None = field(
        default=None,
        metadata={
            "name": "ServiceRequestContext",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    request_timestamp: RequestTimestamp = field(
        metadata={
            "name": "RequestTimestamp",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    account_id: str | None = field(
        default=None,
        metadata={
            "name": "AccountId",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    account_key: str | None = field(
        default=None,
        metadata={
            "name": "AccountKey",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    address: str | None = field(
        default=None,
        metadata={
            "name": "Address",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    requestor_ref: RequestorRef = field(
        metadata={
            "name": "RequestorRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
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
