from __future__ import annotations

from dataclasses import dataclass

from .deck_entrance_couple_ref_structure import DeckEntranceCoupleRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckEntranceCoupleRef(DeckEntranceCoupleRefStructure):
    """
    Reference to a DECK ENTRANCE COUPLE. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
