from __future__ import annotations

from dataclasses import dataclass, field

from .railway_junction_version_structure import RailwayJunctionVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RailwayJunction(RailwayJunctionVersionStructure):
    """
    A type of INFRASTRUCTURE POINT used to describe a RAILWAY network.

    Attributes:
        id: Identifier of RAILWAY JUNCTION.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
