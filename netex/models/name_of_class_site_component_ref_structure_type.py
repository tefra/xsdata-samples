from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassSiteComponentRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    SiteComponent.
    """

    ACCESS_SPACE = "AccessSpace"
    BOARDING_POSITION = "BoardingPosition"
    ENTRANCE = "Entrance"
    MONITORED_VEHICLE_SHARING_PARKING_BAY = "MonitoredVehicleSharingParkingBay"
    PARKING_AREA = "ParkingArea"
    PARKING_BAY = "ParkingBay"
    PARKING_COMPONENT = "ParkingComponent"
    PARKING_ENTRANCE_FOR_VEHICLES = "ParkingEntranceForVehicles"
    PARKING_PASSENGER_ENTRANCE = "ParkingPassengerEntrance"
    POINT_OF_INTEREST_ENTRANCE = "PointOfInterestEntrance"
    POINT_OF_INTEREST_SPACE = "PointOfInterestSpace"
    POINT_OF_INTEREST_VEHICLE_ENTRANCE = "PointOfInterestVehicleEntrance"
    QUAY = "Quay"
    RECHARGING_BAY = "RechargingBay"
    STOP_PLACE_ENTRANCE = "StopPlaceEntrance"
    STOP_PLACE_VEHICLE_ENTRANCE = "StopPlaceVehicleEntrance"
    TAXI_PARKING_AREA = "TaxiParkingArea"
    TAXI_STAND = "TaxiStand"
    VEHICLE_POOLING_PARKING_AREA = "VehiclePoolingParkingArea"
    VEHICLE_POOLING_PARKING_BAY = "VehiclePoolingParkingBay"
    VEHICLE_SHARING_PARKING_AREA = "VehicleSharingParkingArea"
    VEHICLE_SHARING_PARKING_BAY = "VehicleSharingParkingBay"
    VEHICLE_STOPPING_PLACE = "VehicleStoppingPlace"
    VEHICLE_STOPPING_POSITION = "VehicleStoppingPosition"
