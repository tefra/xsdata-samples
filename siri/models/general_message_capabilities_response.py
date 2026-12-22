from __future__ import annotations

from dataclasses import dataclass

from siri.models.general_message_capabilities_response_structure import (
    GeneralMessageCapabilitiesResponseStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class GeneralMessageCapabilitiesResponse(
    GeneralMessageCapabilitiesResponseStructure
):
    """
    Capabilities for General Message Service.

    Answers a GeneralMessageCapabilitiesResponse.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
