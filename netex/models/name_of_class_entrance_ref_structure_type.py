from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassEntranceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    Entrance.
    """

    ENTRANCE = "Entrance"
    PARKING_ENTRANCE_FOR_VEHICLES = "ParkingEntranceForVehicles"
    PARKING_PASSENGER_ENTRANCE = "ParkingPassengerEntrance"
    POINT_OF_INTEREST_ENTRANCE = "PointOfInterestEntrance"
    POINT_OF_INTEREST_VEHICLE_ENTRANCE = "PointOfInterestVehicleEntrance"
    STOP_PLACE_ENTRANCE = "StopPlaceEntrance"
    STOP_PLACE_VEHICLE_ENTRANCE = "StopPlaceVehicleEntrance"
