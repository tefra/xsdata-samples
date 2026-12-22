from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.connection_links_delivery_structure import (
    ConnectionLinksDeliveryStructure,
)
from siri.models.extensions_structure import ExtensionsStructure

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class ConnectionLinksDiscoveryAnswer:
    class Meta:
        namespace = "http://wsdl.siri.org.uk"

    answer: ConnectionLinksDeliveryStructure = field(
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
