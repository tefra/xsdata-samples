from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class AllModesEnumeration(StrEnum):
    """
    All MODEs (PUBLIC TRANSPORT MODEs and PERSONAL MODEs).

    Attributes:
        ALL:
        ANY_MODE:
        UNKNOWN:
        AIR:
        BUS:
        TROLLEY_BUS:
        TRAM:
        COACH:
        RAIL:
        INTERCITY_RAIL: DEPRECATED. Use mode rail with RailSubmode
            longDistance. -v2.0
        URBAN_RAIL: DEPRECATED. Use mode metro with MetroSubmode
            urbanRail (or in some few cases rail with RailSubmode
            local). -v2.0
        METRO:
        WATER:
        FERRY:
        CABLEWAY:
        FUNICULAR:
        LIFT:
        SNOW_AND_ICE:
        TAXI:
        SELF_DRIVE: See pti12_x.
        FOOT:
        BICYCLE:
        MOTORCYCLE:
        SCOOTER:
        CAR:
        SHUTTLE:
    """

    ALL = "all"
    ANY_MODE = "anyMode"
    UNKNOWN = "unknown"
    AIR = "air"
    BUS = "bus"
    TROLLEY_BUS = "trolleyBus"
    TRAM = "tram"
    COACH = "coach"
    RAIL = "rail"
    INTERCITY_RAIL = "intercityRail"
    URBAN_RAIL = "urbanRail"
    METRO = "metro"
    WATER = "water"
    FERRY = "ferry"
    CABLEWAY = "cableway"
    FUNICULAR = "funicular"
    LIFT = "lift"
    SNOW_AND_ICE = "snowAndIce"
    TAXI = "taxi"
    SELF_DRIVE = "selfDrive"
    FOOT = "foot"
    BICYCLE = "bicycle"
    MOTORCYCLE = "motorcycle"
    SCOOTER = "scooter"
    CAR = "car"
    SHUTTLE = "shuttle"
