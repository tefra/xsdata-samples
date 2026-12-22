from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.check_status_response_body_structure import (
    CheckStatusResponseBodyStructure,
)
from siri.models.extensions_structure import ExtensionsStructure
from siri.models.producer_response_endpoint_structure import (
    ProducerResponseEndpointStructure,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class CheckStatusAnswer:
    class Meta:
        namespace = "http://wsdl.siri.org.uk"

    check_status_answer_info: ProducerResponseEndpointStructure = field(
        metadata={
            "name": "CheckStatusAnswerInfo",
            "type": "Element",
            "namespace": "",
        }
    )
    answer: CheckStatusResponseBodyStructure = field(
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
