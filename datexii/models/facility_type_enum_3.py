from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/reroutingManagementEnhanced"


class FacilityTypeEnum3(StrEnum):
    CAR_PARK = "carPark"
    PARKING = "parking"
    PUBLIC_TRANSPORT = "publicTransport"
    PARK_AND_DRIVE = "parkAndDrive"
    PARK_AND_RIDE = "parkAndRide"
    PARK_AND_CYCLE = "parkAndCycle"
    PARK_AND_WALK = "parkAndWalk"
    KISS_AND_RIDE = "kissAndRide"
    LIFTSHARE = "liftshare"
    CAR_SHARING = "carSharing"
    REST_AREA = "restArea"
    SERVICE_AREA = "serviceArea"
    EVENT_PARKING = "eventParking"
    DROP_OFF = "dropOff"
    OVERNIGHT_PARKING = "overnightParking"
    POINT_OF_INTEREST = "pointOfInterest"
    OTHER = "other"
    EXTENDED = "_extended"
