from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class QuayTypeEnumeration(StrEnum):
    """
    Allowed values for QUAY Component Types.

    Special is the structure for rail, which allows a hierarchy.
    railIslandPlatform is the full platform positioned between two tracks,
    railPlatform is a side platform facing the track and railPlatformSector
    is a sector of such a railPlatform. A similar hierarchy is defined for
    a metro station layout.

    Attributes:
        AIRLINE_GATE:
        RAIL_PLATFORM:
        RAIL_ISLAND_PLATFORM:
        RAIL_PLATFORM_SECTOR:
        METRO_PLATFORM:
        METRO_ISLAND_PLATFORM:
        METRO_ISLAND_PLATFORM_SECTOR:
        COACH_STOP:
        BUS_STOP:
        BUS_PLATFORM:
        BUS_BAY:
        TRAM_PLATFORM:
        TRAM_STOP:
        BOAT_QUAY:
        FERRY_LANDING:
        TELECABIN_PLATFORM: +v1.2
        TAXI_STAND:
        SET_DOWN_PLACE:
        VEHICLE_LOADING_PLACE:
        HANDICAPPED_LEVEL_BOARDING_SECTOR:
        MULTIMODAL:
        BUS_STOP_WITHIN_ROADWAY_BOARDING: Bus stop directly on street.
            This means people waiting to board will literally be
            standing on the street. The usual elements of a stop (pole,
            bank, information) usually are present at the road side.
            Often there are markings on the floor and sometimes also
            traffic lights stopping the traffic for boarding and
            alighting. Often the area to wait is on the side of the road
            and the BOARDING POSITION could indicate, where to
            board/alight. However, BOARDING POSITIONs are often not
            modeled. +v2.0
        TRAM_STOP_WITHIN_ROADWAY_BOARDING: Tram stop directly on street.
            This means people waiting to board will literally be
            standing on the street. The usual elements of a stop (pole,
            bank, information) usually are present at the road side.
            Often there are markings on the floor and sometimes also
            traffic lights stopping the traffic for boarding and
            alighting. Often the area to wait is on the side of the road
            and the BOARDING POSITION could indicate, where to
            board/alight. However, BOARDING POSITIONs are often not
            modeled. +v2.0
        OTHER:
    """

    AIRLINE_GATE = "airlineGate"
    RAIL_PLATFORM = "railPlatform"
    RAIL_ISLAND_PLATFORM = "railIslandPlatform"
    RAIL_PLATFORM_SECTOR = "railPlatformSector"
    METRO_PLATFORM = "metroPlatform"
    METRO_ISLAND_PLATFORM = "metroIslandPlatform"
    METRO_ISLAND_PLATFORM_SECTOR = "metroIslandPlatformSector"
    COACH_STOP = "coachStop"
    BUS_STOP = "busStop"
    BUS_PLATFORM = "busPlatform"
    BUS_BAY = "busBay"
    TRAM_PLATFORM = "tramPlatform"
    TRAM_STOP = "tramStop"
    BOAT_QUAY = "boatQuay"
    FERRY_LANDING = "ferryLanding"
    TELECABIN_PLATFORM = "telecabinPlatform"
    TAXI_STAND = "taxiStand"
    SET_DOWN_PLACE = "setDownPlace"
    VEHICLE_LOADING_PLACE = "vehicleLoadingPlace"
    HANDICAPPED_LEVEL_BOARDING_SECTOR = "handicappedLevelBoardingSector"
    MULTIMODAL = "multimodal"
    BUS_STOP_WITHIN_ROADWAY_BOARDING = "busStopWithinRoadwayBoarding"
    TRAM_STOP_WITHIN_ROADWAY_BOARDING = "tramStopWithinRoadwayBoarding"
    OTHER = "other"
