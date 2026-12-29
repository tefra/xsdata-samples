from __future__ import annotations

from dataclasses import dataclass, field

from .luggage_spot_version_structure import LuggageSpotVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LuggageSpot(LuggageSpotVersionStructure):
    """
    A designated space to stow a passenger's luggage onboard.+v2.0.

    Attributes:
        id: Identifier of LUGGAGE SPOT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
