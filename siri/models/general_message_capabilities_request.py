from __future__ import annotations

from dataclasses import dataclass

from siri.models.service_capabilities_request_structure import (
    ServiceCapabilitiesRequestStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class GeneralMessageCapabilitiesRequest(ServiceCapabilitiesRequestStructure):
    """
    Request for information about General Message Service Capabilities.

    Answered with a GeneralMessageCapabilitiesResponse.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
