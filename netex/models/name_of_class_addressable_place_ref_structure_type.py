from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassAddressablePlaceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    AddressablePlace.
    """

    ACCESS_SPACE = "AccessSpace"
    ADDRESSABLE_PLACE = "AddressablePlace"
    BOARDING_POSITION = "BoardingPosition"
    ENTRANCE = "Entrance"
    EQUIPMENT_PLACE = "EquipmentPlace"
    GARAGE = "Garage"
    MONITORED_VEHICLE_SHARING_PARKING_BAY = "MonitoredVehicleSharingParkingBay"
    PARKING = "Parking"
    PARKING_AREA = "ParkingArea"
    PARKING_BAY = "ParkingBay"
    PARKING_COMPONENT = "ParkingComponent"
    PARKING_ENTRANCE_FOR_VEHICLES = "ParkingEntranceForVehicles"
    PARKING_PASSENGER_ENTRANCE = "ParkingPassengerEntrance"
    POINT_OF_INTEREST = "PointOfInterest"
    POINT_OF_INTEREST_ENTRANCE = "PointOfInterestEntrance"
    POINT_OF_INTEREST_SPACE = "PointOfInterestSpace"
    POINT_OF_INTEREST_VEHICLE_ENTRANCE = "PointOfInterestVehicleEntrance"
    QUAY = "Quay"
    RECHARGING_BAY = "RechargingBay"
    RECHARGING_STATION = "RechargingStation"
    SERVICE_SITE = "ServiceSite"
    STOP_PLACE = "StopPlace"
    STOP_PLACE_ENTRANCE = "StopPlaceEntrance"
    STOP_PLACE_VEHICLE_ENTRANCE = "StopPlaceVehicleEntrance"
    TAXI_PARKING_AREA = "TaxiParkingArea"
    TAXI_RANK = "TaxiRank"
    TAXI_STAND = "TaxiStand"
    VEHICLE_MEETING_PLACE = "VehicleMeetingPlace"
    VEHICLE_POOLING_MEETING_PLACE = "VehiclePoolingMeetingPlace"
    VEHICLE_POOLING_PARKING_AREA = "VehiclePoolingParkingArea"
    VEHICLE_POOLING_PARKING_BAY = "VehiclePoolingParkingBay"
    VEHICLE_SHARING_PARKING_AREA = "VehicleSharingParkingArea"
    VEHICLE_SHARING_PARKING_BAY = "VehicleSharingParkingBay"
    VEHICLE_STOPPING_PLACE = "VehicleStoppingPlace"
    VEHICLE_STOPPING_POSITION = "VehicleStoppingPosition"
