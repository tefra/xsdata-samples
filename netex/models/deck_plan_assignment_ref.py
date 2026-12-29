from __future__ import annotations

from dataclasses import dataclass

from .deck_plan_assignment_ref_structure import DeckPlanAssignmentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckPlanAssignmentRef(DeckPlanAssignmentRefStructure):
    """
    Reference to a DECK PLAN ASSIGNMENT. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
