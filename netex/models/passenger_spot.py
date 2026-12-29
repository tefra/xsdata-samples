from __future__ import annotations

from dataclasses import dataclass, field

from .passenger_spot_version_structure import PassengerSpotVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerSpot(PassengerSpotVersionStructure):
    """
    A designated seat or other space for a passenger within a given DECK
    SPACE. +v2.0.

    Attributes:
        id: Identifier of PASSENGER SPOT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
