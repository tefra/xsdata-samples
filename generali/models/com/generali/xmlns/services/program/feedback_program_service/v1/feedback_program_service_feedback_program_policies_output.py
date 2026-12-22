from __future__ import annotations

from dataclasses import dataclass, field

from generali.models.com.generali.xmlns.services.program.feedback_program_service.v1.feedback_program_service_feedback_program_policies_output_body import (
    FeedbackProgramServiceFeedbackProgramPoliciesOutputBody,
)
from generali.models.com.generali.xmlns.services.program.feedback_program_service.v1.feedback_program_service_feedback_program_policies_output_header import (
    FeedbackProgramServiceFeedbackProgramPoliciesOutputHeader,
)

__NAMESPACE__ = (
    "http://xmlns.generali.com/services/program/FeedbackProgramService/v1"
)


@dataclass(kw_only=True)
class FeedbackProgramServiceFeedbackProgramPoliciesOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: (
        FeedbackProgramServiceFeedbackProgramPoliciesOutputHeader | None
    ) = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: FeedbackProgramServiceFeedbackProgramPoliciesOutputBody = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )
