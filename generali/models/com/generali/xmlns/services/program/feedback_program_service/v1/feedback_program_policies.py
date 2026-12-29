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
    class Meta:
        namespace = "http://xmlns.generali.com/services/program/FeedbackProgramService/v1"

    consumer_id: str = field(
        metadata={
            "name": "ConsumerID",
            "type": "Element",
            "doc": "Consumer's ID or token. Maps to a username or ID in GeR.",
        }
    )
    transmission_id: str | None = field(
        default=None,
        metadata={
            "name": "TransmissionID",
            "type": "Element",
            "doc": (
                "Event which triggered this update by the consumer. Maps to "
                "PCR transmission key."
            ),
        },
    )
    program_id: str | None = field(
        default=None,
        metadata={
            "name": "ProgramID",
            "type": "Element",
            "doc": "Program reference in GeR.",
        },
    )
    local_program_id: str | None = field(
        default=None,
        metadata={
            "name": "LocalProgramID",
            "type": "Element",
            "doc": "Program identifier used in the local system.",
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
            "doc": (
                "This identify the stage of the contract, for SIPO could be: "
                "technicalCheck, businessCheck, issuance, final"
            ),
        },
    )
