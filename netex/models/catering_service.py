from __future__ import annotations

from dataclasses import dataclass, field

from .catering_service_version_structure import CateringServiceVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CateringService(CateringServiceVersionStructure):
    """
    Specialisation of LOCAL SERVICE dedicated to catering service.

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
