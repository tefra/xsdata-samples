from __future__ import annotations

from dataclasses import dataclass

from .deck_plan_assignment_version_structure import (
    DeckPlanAssignmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckPlanAssignment(DeckPlanAssignmentVersionStructure):
    """
    The allocation of a DECK PLAN to all or part of a specific VEHICLE
    JOURNEY and /or VEHICLE TYPE and/or TRAIN ELEMENT. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
