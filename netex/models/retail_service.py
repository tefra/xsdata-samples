from __future__ import annotations

from dataclasses import dataclass, field

from .retail_service_version_structure import RetailServiceVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RetailService(RetailServiceVersionStructure):
    """
    Specialisation of LOCAL SERVICE dedicated to retail services.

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
