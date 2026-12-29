from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassVehicleJourneyStopAssignmentRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    VehicleJourneyStopAssignment.
    """

    DYNAMIC_STOP_ASSIGNMENT = "DynamicStopAssignment"
    VEHICLE_JOURNEY_STOP_ASSIGNMENT = "VehicleJourneyStopAssignment"
