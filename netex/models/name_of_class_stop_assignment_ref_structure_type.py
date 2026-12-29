from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassStopAssignmentRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    StopAssignment.
    """

    DECK_ENTRANCE_ASSIGNMENT = "DeckEntranceAssignment"
    DYNAMIC_STOP_ASSIGNMENT = "DynamicStopAssignment"
    FLEXIBLE_STOP_ASSIGNMENT = "FlexibleStopAssignment"
    NAVIGATION_PATH_ASSIGNMENT = "NavigationPathAssignment"
    PASSENGER_BOARDING_POSITION_ASSIGNMENT = (
        "PassengerBoardingPositionAssignment"
    )
    PASSENGER_STOP_ASSIGNMENT = "PassengerStopAssignment"
    TRAIN_COMPONENT_STOP_ASSIGNMENT = "TrainComponentStopAssignment"
    TRAIN_STOP_ASSIGNMENT = "TrainStopAssignment"
    VEHICLE_JOURNEY_STOP_ASSIGNMENT = "VehicleJourneyStopAssignment"
    VEHICLE_TYPE_STOP_ASSIGNMENT = "VehicleTypeStopAssignment"
