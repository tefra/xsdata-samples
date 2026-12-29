from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class AllPublicTransportModesEnumeration(StrEnum):
    """
    PUBLIC TRANSPORT MODE: A MODE used for public transport services (e.g.,
    by bus, by tram, by metro, by train, by ferry, by ship, by shared taxi
    car, by shared car) under either a CONVENTIONAL MODE OF OPERATION or an
    ALTERNATIVE MODE OF OPERATION (i.e., excluding a PERSONAL MODE OF
    OPERATION).

    Note: Prior to TM 6.2 this was named VEHICLE MODE.

    Attributes:
        ALL: If all modes are meant.
        UNKNOWN: Use only when no other entry applies.
        BUS:
        TROLLEY_BUS: Special type of bus with two overhead wires using
            spring-loaded trolley poles.
        TRAM:
        COACH: Bus for longer-distance service. This value specialises
            from bus through regulation, that the cross multiple
            metropolitan regions and that all passenger area seating.
            Also the seating layout is different.
        RAIL:
        INTERCITY_RAIL: DEPRECATED. Use mode rail with RailSubmode
            longDistance.
        URBAN_RAIL: DEPRECATED. Use mode metro with MetroSubmode
            urbanRail (or in some few cases rail with RailSubmode
            local).
        METRO: Within an urban area. For underground and railway.
        AIR: All air related mode. No special distinction is made.
        WATER: Most water related modes. The only specialisation is the
            mode ferry. In Transmodel also ship was used for this mode.
        CABLEWAY: Can be only two cabins or multiple.
        FUNICULAR: Cable railway on steep slope using two
            counterbalanced carriages.
        SNOW_AND_ICE: A collection for all modes involving snow and ice.
        TAXI:
        FERRY: Ferry can be passenger ferries and/or car ferries. The
            specialisation from water is the detailed schedule and
            usually the very rigid pattern with only a few stops on the
            route.
        LIFT: General Mode for elevators and for Modes moved by cable.
            Especially lifts are not only vertical elevators. If a
            better specialisation applies (like cableway) use that.
        SELF_DRIVE: For all alternative modes where a vehicle is driven
            by the user. See pti12_x.
        ANY_MODE: To be avoided.
        OTHER: Use only when no other entry applies.
    """

    ALL = "all"
    UNKNOWN = "unknown"
    BUS = "bus"
    TROLLEY_BUS = "trolleyBus"
    TRAM = "tram"
    COACH = "coach"
    RAIL = "rail"
    INTERCITY_RAIL = "intercityRail"
    URBAN_RAIL = "urbanRail"
    METRO = "metro"
    AIR = "air"
    WATER = "water"
    CABLEWAY = "cableway"
    FUNICULAR = "funicular"
    SNOW_AND_ICE = "snowAndIce"
    TAXI = "taxi"
    FERRY = "ferry"
    LIFT = "lift"
    SELF_DRIVE = "selfDrive"
    ANY_MODE = "anyMode"
    OTHER = "other"
