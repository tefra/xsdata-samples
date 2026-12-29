from __future__ import annotations

from dataclasses import dataclass

from .deck_component_ref_structure import DeckComponentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckEntranceRefStructure(DeckComponentRefStructure):
    """
    Type for a reference to a DECK ENTRANCE.
    """
