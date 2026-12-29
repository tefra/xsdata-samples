from __future__ import annotations

from dataclasses import dataclass

from .deck_ref_structure import DeckRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckRef(DeckRefStructure):
    """
    Reference to a DECK. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
