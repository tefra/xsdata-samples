from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class OccupancyEnumeration(StrEnum):
    """
    Passenger load status of a VEHICLE - GTFS-R / TPEG Pts045. +v2.0.

    Attributes:
        UNKNOWN: Unknown. Maps to TPEG Pts45_0.
        EMPTY: The vehicle is considered empty by most measures, and has
            few or no passengers onboard, but is still accepting
            passengers. Maps to GTFS-R "EMPTY".
        MANY_SEATS_AVAILABLE: The vehicle has a large percentage of
            seats available. What percentage of free seats out of the
            total seats available is to be considered large enough to
            fall into this category is determined at the discretion of
            the producer. Maps to GTFS-R "MANY_SEATS_AVAILABLE" / TPEG
            Pts45_1, many seats available.
        FEW_SEATS_AVAILABLE: The vehicle has a small percentage of seats
            available. What percentage of free seats out of the total
            seats available is to be considered small enough to fall
            into this category is determined at the discretion of the
            producer. Maps to GTFS-R "FEW_SEATS_AVAILABLE" / TPEG
            Pts45_2, few seats available.
        STANDING_ROOM_ONLY: The vehicle can currently accommodate only
            standing passengers. Standing room only (and TPEG Pts45_3,
            no seats available). Maps to GTFS-R "STANDING_ROOM_ONLY" /
            TPEG Pts45_4.
        CRUSHED_STANDING_ROOM_ONLY: The vehicle can currently
            accommodate only standing passengers and has limited space
            for them. Maps to GTFS-R "CRUSHED_STANDING_ROOM_ONLY".
        FULL: Depends on the MODE and MODE OF OPERATION. In general the
            vehicle will be at capacity at departure. Maps to GTFS-R
            "FULL" / TPEG Pts45_5, full.
        NOT_ACCEPTING_PASSENGERS: The vehicle cannot accept passengers.
            Maps to GTFS-R "NOT_ACCEPTING_PASSENGERS"
        UNDEFINED: Undefined occupancy- Maps to TPEG Pts45_255.
        SEATS_AVAILABLE: (SIRI 2.1) deprecated - use a more specific
            value
        STANDING_AVAILABLE: (SIRI 2.1) deprecated - use a more specific
            value
    """

    UNKNOWN = "unknown"
    EMPTY = "empty"
    MANY_SEATS_AVAILABLE = "manySeatsAvailable"
    FEW_SEATS_AVAILABLE = "fewSeatsAvailable"
    STANDING_ROOM_ONLY = "standingRoomOnly"
    CRUSHED_STANDING_ROOM_ONLY = "crushedStandingRoomOnly"
    FULL = "full"
    NOT_ACCEPTING_PASSENGERS = "notAcceptingPassengers"
    UNDEFINED = "undefined"
    SEATS_AVAILABLE = "seatsAvailable"
    STANDING_AVAILABLE = "standingAvailable"
