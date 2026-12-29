from __future__ import annotations

from dataclasses import dataclass, field

from .fleet_version_structure import FleetVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class Fleet(FleetVersionStructure):
    """
    A set of vehicles of any type. +v1.2.2.

    Attributes:
        id: Identifier of FLEET.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
