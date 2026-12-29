from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_passenger_boarding_position_assignment_ref_structure_type import (
    NameOfClassPassengerBoardingPositionAssignmentRefStructureType,
)
from .stop_assignment_ref_structure import StopAssignmentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerBoardingPositionAssignmentRefStructure(
    StopAssignmentRefStructure
):
    """
    Type for a reference to a PASSENGER BOARDING POSITION ASSIGNMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            PassengerBoardingPositionAssignmentRefStructure
    """

    name_of_ref_class: NameOfClassPassengerBoardingPositionAssignmentRefStructureType = field(
        default=NameOfClassPassengerBoardingPositionAssignmentRefStructureType.PASSENGER_BOARDING_POSITION_ASSIGNMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
