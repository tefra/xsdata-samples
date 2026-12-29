from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassVehicleMeetingPointAssignmentRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    VehicleMeetingPointAssignment.
    """

    DYNAMIC_VEHICLE_MEETING_POINT_ASSIGNMENT = (
        "DynamicVehicleMeetingPointAssignment"
    )
    VEHICLE_MEETING_POINT_ASSIGNMENT = "VehicleMeetingPointAssignment"
