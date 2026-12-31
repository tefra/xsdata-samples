from __future__ import annotations

from dataclasses import dataclass, field
from xml.etree.ElementTree import QName

__NAMESPACE__ = (
    "http://xmlns.generali.com/services/program/FeedbackProgramService/v1"
)


@dataclass(kw_only=True)
class FeedbackProgramServiceFeedbackProgramPoliciesOutputBodyFault:
    class Meta:
        global_type = False

    faultcode: QName = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )
    faultstring: str = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )
    faultactor: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
        },
    )
    detail: object | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
        },
    )
