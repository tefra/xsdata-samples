from __future__ import annotations

from dataclasses import dataclass, field

from .deck_entrance_version_structure import DeckEntranceVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckEntrance(DeckEntranceVersionStructure):
    """
    An entrance to or within a DECK. +v2.0.

    Attributes:
        id: Identifier of DECK ENTRANCE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
