from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class PerspectiveEnumeration(StrEnum):
    """
    Values for perspectives.

    :cvar GENERAL: DEPRECATED since SIRI 2.3, use anywhere instead.
        -v2.3
    :cvar STOP_POINT: DEPRECATED since SIRI 2.3, use atStopPoint
        instead. -v2.3
    :cvar VEHICLE_JOURNEY: DEPRECATED since SIRI 2.3, use onBoardVehicle
        instead. -v2.3
    :cvar ANYWHERE: Bird's eye perspective; e.g., passenger looks at an
        overview of situations on a network map. +v2.3
    :cvar AT_STOP_POINT: From the passengers' perspective at a specific
        stop; e.g., at a display on a platform during interchange. +v2.3
    :cvar ON_BOARD_VEHICLE: From the passengers' perspective while on
        board a specific vehicle; e.g., at an onboard display while
        moving in a vehicle. +v2.3
    :cvar WHILE_PLANNING_TRIP: From the passengers' perspective while
        plannig a trip; e.g., while using a trip search application on a
        smartphone. +v2.3
    """

    GENERAL = "general"
    STOP_POINT = "stopPoint"
    VEHICLE_JOURNEY = "vehicleJourney"
    ANYWHERE = "anywhere"
    AT_STOP_POINT = "atStopPoint"
    ON_BOARD_VEHICLE = "onBoardVehicle"
    WHILE_PLANNING_TRIP = "whilePlanningTrip"
