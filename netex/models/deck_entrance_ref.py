from __future__ import annotations

from dataclasses import dataclass

from .deck_entrance_ref_structure import DeckEntranceRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckEntranceRef(DeckEntranceRefStructure):
    """
    Reference to a DECK ENTRANCE. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
