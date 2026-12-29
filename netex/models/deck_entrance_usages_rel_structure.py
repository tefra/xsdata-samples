from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .deck_entrance_usage import DeckEntranceUsage
from .strict_containment_aggregation_structure import (
    StrictContainmentAggregationStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckEntranceUsagesRelStructure(StrictContainmentAggregationStructure):
    """
    Type for a list of DECK ENTRANCE USAGEs.
    """

    class Meta:
        name = "deckEntranceUsages_RelStructure"

    deck_entrance_usage: Sequence[DeckEntranceUsage] = field(
        default_factory=list,
        metadata={
            "name": "DeckEntranceUsage",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
