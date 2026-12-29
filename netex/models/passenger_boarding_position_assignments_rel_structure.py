from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .deck_entrance_assignments_rel_structure import DeckEntranceAssignment
from .passenger_boarding_position_assignment import (
    PassengerBoardingPositionAssignment,
)
from .passenger_boarding_position_assignment_ref import (
    PassengerBoardingPositionAssignmentRef,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerBoardingPositionAssignmentsRelStructure(
    ContainmentAggregationStructure
):
    """
    Type for a list of references to a PASSENGER BOARDING POSITION
    ASSIGNMENT.
    """

    class Meta:
        name = "passengerBoardingPositionAssignments_RelStructure"

    passenger_boarding_position_assignment_ref_or_passenger_boarding_position_assignment_or_deck_entrance_assignment: Sequence[
        PassengerBoardingPositionAssignmentRef
        | PassengerBoardingPositionAssignment
        | DeckEntranceAssignment
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "PassengerBoardingPositionAssignmentRef",
                    "type": PassengerBoardingPositionAssignmentRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "PassengerBoardingPositionAssignment",
                    "type": PassengerBoardingPositionAssignment,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "DeckEntranceAssignment",
                    "type": DeckEntranceAssignment,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
