from __future__ import annotations

from dataclasses import dataclass

from siri.models.general_message_service_capabilities_structure import (
    GeneralMessageServiceCapabilitiesStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class GeneralMessageServiceCapabilities(
    GeneralMessageServiceCapabilitiesStructure
):
    """
    Capabilities of General Message Service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
