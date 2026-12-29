from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class RailSubmodeEnumeration(StrEnum):
    """
    Values for Rail MODEs of TRANSPORT: TPEG pti_table_02, train link
    loc_table_13.

    Attributes:
        UNKNOWN:
        LOCAL:
        HIGH_SPEED_RAIL: See ERA B.4.7009 - Name: Item description code:
            (8 high speed train). Long distance train formed by a unit
            capable for high speed running on high speed or normal lines
            most modern train unit
        SUBURBAN_RAILWAY: See ERA B.4.7009 - Name: Item description
            code: . (12 suburban) Regional train organised by the
            regional government public transport in and around cities,
            running on its own freeways underground or overground,
            operational running with signals
        REGIONAL_RAIL: See ERA B.4.7009 - Name: Item description code.
            (11 Regional) Regional train organised by the regional
            government even if formed by a unit capable for high speed
            running on high speed lines
        INTERREGIONAL_RAIL: See ERA B.4.7009 - Name: Item description
            code: (10 Interregional) Regional train running in more than
            one region.
        LONG_DISTANCE: See ERA B.4.7009 - Name: Item description code:
            (9 Intercity). Long distance train formed by a unit capable
            for high speed or not running on high speed or normal lines
            modern train unit high quality service restricted stopping
            pattern
        INTERNATIONAL:
        SLEEPER_RAIL_SERVICE:
        NIGHT_RAIL:
        CAR_TRANSPORT_RAIL_SERVICE: See ERA B.4.7009 - Name: Item
            description code: (14 Motor rail) Service transporting
            passenger's motor vehicle passengers are admitted either
            with vehicle only or with or without vehicle Service mode
        LARGE_VEHICLE_TRANSPORT_RAIL_SERVICE: carTransportRailService
            that allows for bigger vehicles than normal cars (e.g.
            truck, bus). +v2.0
        TOURIST_RAILWAY: See ERA B.4.7009 - Name: Item description code:
            (16 Historic train).
        AIRPORT_LINK_RAIL:
        RAIL_SHUTTLE:
        REPLACEMENT_RAIL_SERVICE:
        SPECIAL_TRAIN:
        CROSS_COUNTRY_RAIL:
        RACK_AND_PINION_RAILWAY: See ERA B.4.7009 - Name: Item
            description code: (15 Mountain train) Local train adapted
            for running in mountain railway lines.
    """

    UNKNOWN = "unknown"
    LOCAL = "local"
    HIGH_SPEED_RAIL = "highSpeedRail"
    SUBURBAN_RAILWAY = "suburbanRailway"
    REGIONAL_RAIL = "regionalRail"
    INTERREGIONAL_RAIL = "interregionalRail"
    LONG_DISTANCE = "longDistance"
    INTERNATIONAL = "international"
    SLEEPER_RAIL_SERVICE = "sleeperRailService"
    NIGHT_RAIL = "nightRail"
    CAR_TRANSPORT_RAIL_SERVICE = "carTransportRailService"
    LARGE_VEHICLE_TRANSPORT_RAIL_SERVICE = "largeVehicleTransportRailService"
    TOURIST_RAILWAY = "touristRailway"
    AIRPORT_LINK_RAIL = "airportLinkRail"
    RAIL_SHUTTLE = "railShuttle"
    REPLACEMENT_RAIL_SERVICE = "replacementRailService"
    SPECIAL_TRAIN = "specialTrain"
    CROSS_COUNTRY_RAIL = "crossCountryRail"
    RACK_AND_PINION_RAILWAY = "rackAndPinionRailway"
