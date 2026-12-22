from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_service_capabilities_response_structure import (
    AbstractServiceCapabilitiesResponseStructure,
)
from siri.models.control_action_permissions import ControlActionPermissions
from siri.models.control_action_service_capabilities import (
    ControlActionServiceCapabilities,
)
from siri.models.extensions_1 import Extensions1

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ControlActionCapabilitiesResponseStructure(
    AbstractServiceCapabilitiesResponseStructure
):
    """
    Type for Delivery for Control Action Service.

    :ivar control_action_service_capabilities:
    :ivar control_action_permissions:
    :ivar extensions:
    :ivar version: Version number of response. Fixed
    """

    control_action_service_capabilities: (
        ControlActionServiceCapabilities | None
    ) = field(
        default=None,
        metadata={
            "name": "ControlActionServiceCapabilities",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    control_action_permissions: ControlActionPermissions | None = field(
        default=None,
        metadata={
            "name": "ControlActionPermissions",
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
