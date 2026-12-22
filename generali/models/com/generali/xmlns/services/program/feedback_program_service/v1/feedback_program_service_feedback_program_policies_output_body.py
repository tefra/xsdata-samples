from __future__ import annotations

from dataclasses import dataclass, field

from generali.models.com.generali.xmlns.services.program.feedback_program_service.v1.feedback_program_policies_response import (
    FeedbackProgramPoliciesResponse,
)
from generali.models.com.generali.xmlns.services.program.feedback_program_service.v1.feedback_program_service_feedback_program_policies_output_body_fault import (
    FeedbackProgramServiceFeedbackProgramPoliciesOutputBodyFault,
)

__NAMESPACE__ = (
    "http://xmlns.generali.com/services/program/FeedbackProgramService/v1"
)


@dataclass(kw_only=True)
class FeedbackProgramServiceFeedbackProgramPoliciesOutputBody:
    class Meta:
        global_type = False

    feedback_program_policies_response: (
        FeedbackProgramPoliciesResponse | None
    ) = field(
        default=None,
        metadata={
            "name": "FeedbackProgramPoliciesResponse",
            "type": "Element",
            "namespace": "http://xmlns.generali.com/services/program/FeedbackProgramService/v1",
        },
    )
    fault: (
        FeedbackProgramServiceFeedbackProgramPoliciesOutputBodyFault | None
    ) = field(
        default=None,
        metadata={
            "name": "Fault",
            "type": "Element",
            "namespace": "http://schemas.xmlsoap.org/soap/envelope/",
        },
    )
