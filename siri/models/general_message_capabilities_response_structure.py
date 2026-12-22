from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_service_capabilities_response_structure import (
    AbstractServiceCapabilitiesResponseStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.general_message_permissions import GeneralMessagePermissions
from siri.models.general_message_service_capabilities import (
    GeneralMessageServiceCapabilities,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class GeneralMessageCapabilitiesResponseStructure(
    AbstractServiceCapabilitiesResponseStructure
):
    """
    Type for Delivery for General MessageService.

    :ivar general_message_service_capabilities:
    :ivar general_message_permissions:
    :ivar extensions:
    :ivar version: Version number of response. Fixed
    """

    general_message_service_capabilities: (
        GeneralMessageServiceCapabilities | None
    ) = field(
        default=None,
        metadata={
            "name": "GeneralMessageServiceCapabilities",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    general_message_permissions: GeneralMessagePermissions | None = field(
        default=None,
        metadata={
            "name": "GeneralMessagePermissions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    version: str = field(
        default="2.3",
        metadata={
            "type": "Attribute",
        },
    )
