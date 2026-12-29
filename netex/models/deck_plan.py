from __future__ import annotations

from dataclasses import dataclass, field

from .deck_plan_version_structure import DeckPlanVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckPlan(DeckPlanVersionStructure):
    """
    A plan for the layout of seating and other areas of use of an entire
    VEHICLE (train, coach, vessel etc.) or individual TRAIN ELEMENT for all
    or part of a journey. +v2.0.

    Attributes:
        id: Identifier of DECK PLAN.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
