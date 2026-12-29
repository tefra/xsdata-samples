from __future__ import annotations

from dataclasses import dataclass

from .deck_entrance_usage_ref_structure import DeckEntranceUsageRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckEntranceUsageRef(DeckEntranceUsageRefStructure):
    """
    Reference to a DECK ENTRANCE USAGE. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
