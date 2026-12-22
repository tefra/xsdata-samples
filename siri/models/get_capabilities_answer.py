from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.capabilities_response_structure import (
    CapabilitiesResponseStructure,
)
from siri.models.extensions_structure import ExtensionsStructure

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class GetCapabilitiesAnswer:
    class Meta:
        namespace = "http://wsdl.siri.org.uk"

    answer: CapabilitiesResponseStructure = field(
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
