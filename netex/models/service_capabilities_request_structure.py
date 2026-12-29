from __future__ import annotations

from dataclasses import dataclass, field

from .abstract_service_request_structure import AbstractServiceRequestStructure
from .extensions_1 import Extensions1

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ServiceCapabilitiesRequestStructure(AbstractServiceRequestStructure):
    """
    Type for ServcieCapabilities request.

    Attributes:
        participant_permissions: Whether to include the requestors
            permissions in the response. Only applies if Access control
            capability supported. Default is 'false'.
        extensions:
        version: Version number of request. Fixed.
    """

    participant_permissions: bool | None = field(
        default=None,
        metadata={
            "name": "ParticipantPermissions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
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
        default="2.0",
        metadata={
            "type": "Attribute",
        },
    )
