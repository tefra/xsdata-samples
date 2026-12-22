from __future__ import annotations

from dataclasses import dataclass

from siri.models.control_action_service_capabilities_structure import (
    ControlActionServiceCapabilitiesStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ControlActionServiceCapabilities(
    ControlActionServiceCapabilitiesStructure
):
    """
    Capabilities of controlAction Service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
