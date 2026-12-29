from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .deck_navigation_path import DeckNavigationPath
from .strict_containment_aggregation_structure import (
    StrictContainmentAggregationStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckNavigationPathsRelStructure(StrictContainmentAggregationStructure):
    """
    Type for a list of DECK NAVIGATION PATHs.

    Attributes:
        deck_navigation_path: DECK NAVIGATION PATH for a DECK.
    """

    class Meta:
        name = "deckNavigationPaths_RelStructure"

    deck_navigation_path: Sequence[DeckNavigationPath] = field(
        default_factory=list,
        metadata={
            "name": "DeckNavigationPath",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
