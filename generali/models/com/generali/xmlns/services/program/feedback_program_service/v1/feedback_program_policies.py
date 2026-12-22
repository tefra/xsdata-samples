from __future__ import annotations

from dataclasses import dataclass, field

from generali.models.com.generali.xmlns.services.program.feedback_program_service.v1.errors_type import (
    ErrorsType,
)
from generali.models.com.generali.xmlns.services.program.feedback_program_service.v1.policies import (
    Policies,
)
from generali.models.com.generali.xmlns.services.program.feedback_program_service.v1.status import (
    Status,
)

__NAMESPACE__ = (
    "http://xmlns.generali.com/services/program/FeedbackProgramService/v1"
)


@dataclass(kw_only=True)
class FeedbackProgramPolicies:
    """
    :ivar consumer_id: Consumer's ID or token. Maps to a username or ID
        in GeR.
    :ivar transmission_id: Event which triggered this update by the
        consumer. Maps to PCR transmission key.
    :ivar program_id: Program reference in GeR.
    :ivar local_program_id: Program identifier used in the local system.
    :ivar policies:
    :ivar status:
    :ivar errors:
    :ivar action: This identify the stage of the contract, for SIPO
        could be: technicalCheck, businessCheck, issuance, final
    """

    class Meta:
        namespace = "http://xmlns.generali.com/services/program/FeedbackProgramService/v1"

    consumer_id: str = field(
        metadata={
            "name": "ConsumerID",
            "type": "Element",
        }
    )
    transmission_id: str | None = field(
        default=None,
        metadata={
            "name": "TransmissionID",
            "type": "Element",
        },
    )
    program_id: str | None = field(
        default=None,
        metadata={
            "name": "ProgramID",
            "type": "Element",
        },
    )
    local_program_id: str | None = field(
        default=None,
        metadata={
            "name": "LocalProgramID",
            "type": "Element",
        },
    )
    policies: Policies | None = field(
        default=None,
        metadata={
            "name": "Policies",
            "type": "Element",
        },
    )
    status: Status | None = field(
        default=None,
        metadata={
            "name": "Status",
            "type": "Element",
        },
    )
    errors: ErrorsType | None = field(
        default=None,
        metadata={
            "name": "Errors",
            "type": "Element",
        },
    )
    action: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
