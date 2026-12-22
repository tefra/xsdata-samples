from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.control_action_request_structure import (
    ControlActionRequestStructure,
)
from siri.models.extensions_structure import ExtensionsStructure
from siri.models.ws_service_request_info_structure import (
    WsServiceRequestInfoStructure,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class ControlActionRequest2:
    class Meta:
        name = "ControlActionRequest"
        namespace = "http://wsdl.siri.org.uk"

    service_request_info: WsServiceRequestInfoStructure = field(
        metadata={
            "name": "ServiceRequestInfo",
            "type": "Element",
            "namespace": "",
        }
    )
    request: ControlActionRequestStructure = field(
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
