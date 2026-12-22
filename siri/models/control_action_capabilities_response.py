from __future__ import annotations

from dataclasses import dataclass

from siri.models.control_action_capabilities_response_structure import (
    ControlActionCapabilitiesResponseStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ControlActionCapabilitiesResponse(
    ControlActionCapabilitiesResponseStructure
):
    """
    Capabilities for Control Action Service.

    Answers a ControlActionCapabilitiesRequest.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
