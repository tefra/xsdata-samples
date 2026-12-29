from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .deck_path_junction import DeckPathJunction
from .strict_containment_aggregation_structure import (
    StrictContainmentAggregationStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckPathJunctionRefsRelStructure(StrictContainmentAggregationStructure):
    """
    Type for a list of DECK PATH JUNCTIONs.

    Attributes:
        deck_path_junction: DECK PATH JUNCTION for a DECK.
    """

    class Meta:
        name = "deckPathJunctionRefs_RelStructure"

    deck_path_junction: Sequence[DeckPathJunction] = field(
        default_factory=list,
        metadata={
            "name": "DeckPathJunction",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
