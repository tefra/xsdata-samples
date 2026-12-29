from __future__ import annotations

from dataclasses import dataclass

from .deck_space_capacity_ref_structure import DeckSpaceCapacityRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckSpaceCapacityRef(DeckSpaceCapacityRefStructure):
    """
    Reference to a DECK SPACE CAPACITY. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
