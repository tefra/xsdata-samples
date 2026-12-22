from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.extensions_structure import ExtensionsStructure
from siri.models.response_endpoint_structure import ResponseEndpointStructure
from siri.models.subscription_response_body_structure import (
    SubscriptionResponseBodyStructure,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class SubscriptionAnswer:
    class Meta:
        namespace = "http://wsdl.siri.org.uk"

    subscription_answer_info: ResponseEndpointStructure = field(
        metadata={
            "name": "SubscriptionAnswerInfo",
            "type": "Element",
            "namespace": "",
        }
    )
    answer: SubscriptionResponseBodyStructure = field(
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
