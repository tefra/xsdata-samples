from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class ParkingUsageScenarioEnum1(StrEnum):
    AUTOMATED_PARKING_GARAGE = "automatedParkingGarage"
    CAR_SHARING = "carSharing"
    DELIVERY = "delivery"
    DROP_OFF = "dropOff"
    DROP_OFF_MECHANICAL = "dropOffMechanical"
    DROP_OFF_WITH_VALET = "dropOffWithValet"
    EVENT_PARKING = "eventParking"
    GUIDANCE_TO_AVAILABLE_SPACES = "guidanceToAvailableSpaces"
    KISS_AND_RIDE = "kissAndRide"
    LIFTSHARE = "liftshare"
    MOTORWAY_PARKING = "motorwayParking"
    NEARBY_MOTORWAY_PARKING = "nearbyMotorwayParking"
    OVERNIGHT_PARKING = "overnightParking"
    PARK_AND_CYCLE = "parkAndCycle"
    PARK_AND_DRIVE = "parkAndDrive"
    PARK_AND_RIDE = "parkAndRide"
    PARK_AND_WALK = "parkAndWalk"
    POI_PARKING = "poiParking"
    REST_AREA = "restArea"
    SERVICE_AREA = "serviceArea"
    SPECIAL_LOCATION = "specialLocation"
    STAFF_GUIDES_TO_SPACE = "staffGuidesToSpace"
    TRUCK_PARKING = "truckParking"
    VEHICLE_LIFT = "vehicleLift"
    ZONE = "zone"
    OTHER = "other"
    EXTENDED = "_extended"
