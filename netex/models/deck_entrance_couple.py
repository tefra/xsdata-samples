from __future__ import annotations

from dataclasses import dataclass, field

from .deck_entrance_couple_versioned_child_structure import (
    DeckEntranceCoupleVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckEntranceCouple(DeckEntranceCoupleVersionedChildStructure):
    """
    Explicit linking of a pair of DECK ENTRANCEs, e.g. between train
    carriages. +v2.0.

    Attributes:
        id: Identifier of DECK ENTRANCE COUPLE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
