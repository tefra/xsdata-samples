from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .deck_window import DeckWindow
from .deck_window_ref import DeckWindowRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckWindowsRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of DECK WINDOWs.
    """

    class Meta:
        name = "deckWindows_RelStructure"

    deck_window_ref_or_deck_window: Sequence[DeckWindowRef | DeckWindow] = (
        field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "DeckWindowRef",
                        "type": DeckWindowRef,
                        "namespace": "http://www.netex.org.uk/netex",
                    },
                    {
                        "name": "DeckWindow",
                        "type": DeckWindow,
                        "namespace": "http://www.netex.org.uk/netex",
                    },
                ),
                "min_occurs": 1,
            },
        )
    )
