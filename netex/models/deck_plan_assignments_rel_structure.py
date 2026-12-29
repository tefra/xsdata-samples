from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .deck_plan_assignment import DeckPlanAssignment

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckPlanAssignmentsRelStructure(ContainmentAggregationStructure):
    """
    Type for containment in frame of DECK PLAN ASSIGNMENTs.
    """

    class Meta:
        name = "deckPlanAssignments_RelStructure"

    deck_plan_assignment: Sequence[DeckPlanAssignment] = field(
        default_factory=list,
        metadata={
            "name": "DeckPlanAssignment",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
