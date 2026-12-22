from __future__ import annotations

from dataclasses import dataclass

from generali.models.com.generali.xmlns.services.program.feedback_program_service.v1.policy_type import (
    PolicyType,
)

__NAMESPACE__ = (
    "http://xmlns.generali.com/services/program/FeedbackProgramService/v1"
)


@dataclass(kw_only=True)
class Policy(PolicyType):
    class Meta:
        namespace = "http://xmlns.generali.com/services/program/FeedbackProgramService/v1"
