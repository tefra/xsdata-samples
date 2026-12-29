from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassPassengerBoardingPositionAssignmentRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    PassengerBoardingPositionAssignment.
    """

    DECK_ENTRANCE_ASSIGNMENT = "DeckEntranceAssignment"
    PASSENGER_BOARDING_POSITION_ASSIGNMENT = (
        "PassengerBoardingPositionAssignment"
    )
    TRAIN_COMPONENT_STOP_ASSIGNMENT = "TrainComponentStopAssignment"
