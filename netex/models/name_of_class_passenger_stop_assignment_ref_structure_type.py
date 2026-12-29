from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassPassengerStopAssignmentRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    PassengerStopAssignment.
    """

    DYNAMIC_STOP_ASSIGNMENT = "DynamicStopAssignment"
    PASSENGER_STOP_ASSIGNMENT = "PassengerStopAssignment"
    VEHICLE_JOURNEY_STOP_ASSIGNMENT = "VehicleJourneyStopAssignment"
