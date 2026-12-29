from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassVehicleMeetingPlaceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    VehicleMeetingPlace.
    """

    VEHICLE_MEETING_PLACE = "VehicleMeetingPlace"
    VEHICLE_POOLING_MEETING_PLACE = "VehiclePoolingMeetingPlace"
