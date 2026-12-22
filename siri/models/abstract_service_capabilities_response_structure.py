from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.message_ref_structure import MessageRefStructure
from siri.models.participant_ref_structure import ParticipantRefStructure
from siri.models.response_structure import ResponseStructure
from siri.models.service_delivery_error_condition_structure import (
    ServiceDeliveryErrorConditionStructure,
)
from siri.models.status import Status

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AbstractServiceCapabilitiesResponseStructure(ResponseStructure):
    """
    Type for capabilities response.

    :ivar request_message_ref: Arbitrary unique reference to the request
        which gave rise to this message.
    :ivar delegator_address: Address of original Consumer, i.e.
        requesting system to which delegating response is to be
        returned. (since SIRI 2.0)
    :ivar delegator_ref: Identifier of delegating system that originated
        message. (since SIRI 2.0)
    :ivar status:
    :ivar error_condition: Description of any error or warning
        condition.
    """

    request_message_ref: MessageRefStructure | None = field(
        default=None,
        metadata={
            "name": "RequestMessageRef",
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
    status: Status | None = field(
        default=None,
        metadata={
            "name": "Status",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    error_condition: ServiceDeliveryErrorConditionStructure | None = field(
        default=None,
        metadata={
            "name": "ErrorCondition",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
