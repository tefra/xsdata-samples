from __future__ import annotations

from dataclasses import dataclass

from .deck_window_ref_structure import DeckWindowRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckWindowRef(DeckWindowRefStructure):
    """
    Reference to a DECK WINDOW. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
