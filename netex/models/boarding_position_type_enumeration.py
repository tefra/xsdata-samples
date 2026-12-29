from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class BoardingPositionTypeEnumeration(StrEnum):
    """
    Allowed values for BOARDING POSITION Component Types.

    Attributes:
        UNKNOWN:
        DOOR_FROM_AIRLINE_GATE:
        POSITION_ON_RAIL_PLATFORM:
        POSITION_ON_METRO_PLATFORM:
        POSITION_AT_COACH_STOP:
        POSITION_AT_BUS_STOP:
        BOAT_GANGWAY:
        FERRY_GANGWAY:
        TELECABIN_PLATFORM: +v1.2
        SET_DOWN_POINT:
        TAXI_BAY:
        VEHICLE_LOADING_RAMP:
        OTHER:
    """

    UNKNOWN = "unknown"
    DOOR_FROM_AIRLINE_GATE = "doorFromAirlineGate"
    POSITION_ON_RAIL_PLATFORM = "positionOnRailPlatform"
    POSITION_ON_METRO_PLATFORM = "positionOnMetroPlatform"
    POSITION_AT_COACH_STOP = "positionAtCoachStop"
    POSITION_AT_BUS_STOP = "positionAtBusStop"
    BOAT_GANGWAY = "boatGangway"
    FERRY_GANGWAY = "ferryGangway"
    TELECABIN_PLATFORM = "telecabinPlatform"
    SET_DOWN_POINT = "setDownPoint"
    TAXI_BAY = "taxiBay"
    VEHICLE_LOADING_RAMP = "vehicleLoadingRamp"
    OTHER = "other"
