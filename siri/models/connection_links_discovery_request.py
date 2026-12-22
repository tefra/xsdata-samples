from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.connection_links_discovery_request_structure import (
    ConnectionLinksDiscoveryRequestStructure,
)
from siri.models.extensions_structure import ExtensionsStructure

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class ConnectionLinksDiscoveryRequest:
    class Meta:
        namespace = "http://wsdl.siri.org.uk"

    request: ConnectionLinksDiscoveryRequestStructure = field(
        metadata={
            "name": "Request",
            "type": "Element",
            "namespace": "",
        }
    )
    request_extension: ExtensionsStructure = field(
        metadata={
            "name": "RequestExtension",
            "type": "Element",
            "namespace": "",
        }
    )
