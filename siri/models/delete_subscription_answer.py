from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.extensions_structure import ExtensionsStructure
from siri.models.response_endpoint_structure import ResponseEndpointStructure
from siri.models.terminate_subscription_response_structure import (
    TerminateSubscriptionResponseStructure,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class DeleteSubscriptionAnswer:
    class Meta:
        namespace = "http://wsdl.siri.org.uk"

    delete_subscription_answer_info: ResponseEndpointStructure = field(
        metadata={
            "name": "DeleteSubscriptionAnswerInfo",
            "type": "Element",
            "namespace": "",
        }
    )
    answer: TerminateSubscriptionResponseStructure = field(
        metadata={
            "name": "Answer",
            "type": "Element",
            "namespace": "",
        }
    )
    answer_extension: ExtensionsStructure = field(
        metadata={
            "name": "AnswerExtension",
            "type": "Element",
            "namespace": "",
        }
    )
