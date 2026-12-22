from __future__ import annotations

from dataclasses import dataclass

from siri.models.contextualised_request_structure import (
    ContextualisedRequestStructure,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class WsServiceRequestInfoStructure(ContextualisedRequestStructure):
    pass
