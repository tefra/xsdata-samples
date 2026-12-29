from __future__ import annotations

from dataclasses import dataclass, field

from .wire_junction_version_structure import WireJunctionVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class WireJunction(WireJunctionVersionStructure):
    """
    A type of INFRASTRUCTURE POINT used to describe a WIRE network.

    Attributes:
        id: Identifier of WIRE JUNCTION.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
