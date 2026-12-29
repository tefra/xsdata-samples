from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_fleet_value_structure import TypeOfFleetValueStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfFleet(TypeOfFleetValueStructure):
    """
    A classification for a FLEET of VEHICLEs. +v1.2.2.

    Attributes:
        id: Identifier of TYPE OF FLEET.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
