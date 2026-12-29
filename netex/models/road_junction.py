from __future__ import annotations

from dataclasses import dataclass, field

from .road_junction_version_structure import RoadJunctionVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RoadJunction(RoadJunctionVersionStructure):
    """
    A type of INFRASTRUCTURE POINT used to describe a ROAD network.

    Attributes:
        id: Identifier of ROAD JUNCTION.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
