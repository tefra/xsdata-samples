from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.check_status_request_structure import (
    CheckStatusRequestStructure,
)
from siri.models.extensions_structure import ExtensionsStructure

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class CheckStatusRequest2:
    class Meta:
        name = "CheckStatusRequest"
        namespace = "http://wsdl.siri.org.uk"

    request: CheckStatusRequestStructure = field(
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
