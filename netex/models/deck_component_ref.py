from __future__ import annotations

from dataclasses import dataclass

from .deck_component_ref_structure import DeckComponentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckComponentRef(DeckComponentRefStructure):
    """
    Reference to a DECK COMPONENT. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
