from __future__ import annotations

from dataclasses import dataclass, field

from .deck_level_version_structure import DeckLevelVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckLevel(DeckLevelVersionStructure):
    """
    An identified level (1, 2 , 3, etc.) within the DECK PLAN of a VEHICLE
    (boat, train, airplane, etc.) +v2.0.

    Attributes:
        id: Identifier of DECK LEVEL.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
