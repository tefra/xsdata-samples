from __future__ import annotations

from dataclasses import dataclass

from .passenger_boarding_position_assignment_ref_structure import (
    PassengerBoardingPositionAssignmentRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerBoardingPositionAssignmentRef(
    PassengerBoardingPositionAssignmentRefStructure
):
    """
    Reference to a PASSENGER BOARDING POSITION ASSIGNMENT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
