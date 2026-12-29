from __future__ import annotations

from dataclasses import dataclass

from .deck_level_ref_structure import DeckLevelRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckLevelRef(DeckLevelRefStructure):
    """
    Reference to a DECK LEVEL. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
