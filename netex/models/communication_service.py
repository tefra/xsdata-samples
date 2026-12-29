from __future__ import annotations

from dataclasses import dataclass, field

from .communication_service_version_structure import (
    CommunicationServiceVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CommunicationService(CommunicationServiceVersionStructure):
    """
    Specialisation of LOCAL SERVICE dedicated to communication services.

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
