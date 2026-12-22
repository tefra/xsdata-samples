from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.extensions_structure import ExtensionsStructure
from siri.models.stop_points_discovery_request_structure import (
    StopPointsDiscoveryRequestStructure,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class StopPointsDiscoveryRequest:
    class Meta:
        namespace = "http://wsdl.siri.org.uk"

    request: StopPointsDiscoveryRequestStructure = field(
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
