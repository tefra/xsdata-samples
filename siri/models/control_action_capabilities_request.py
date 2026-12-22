from __future__ import annotations

from dataclasses import dataclass

from siri.models.service_capabilities_request_structure import (
    ServiceCapabilitiesRequestStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ControlActionCapabilitiesRequest(ServiceCapabilitiesRequestStructure):
    """
    Request for information about Control Action Service Capabilities.

    Answered with ControlActionCapabilitiesResponse.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
