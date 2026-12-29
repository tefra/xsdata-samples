from __future__ import annotations

from dataclasses import dataclass

from .service_capabilities_request_structure import (
    ServiceCapabilitiesRequestStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DataObjectCapabilitiesRequest(ServiceCapabilitiesRequestStructure):
    """
    Request for information about DATA OBJECT Service Capabilities.

    Answered with DataObjectCapabilitiesResponse.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
