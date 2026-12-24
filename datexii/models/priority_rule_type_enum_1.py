from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


class PriorityRuleTypeEnum1(StrEnum):
    GIVE_WAY = "giveWay"
    GIVE_WAY_TO_ONCOMING_VEHICLES = "giveWayToOncomingVehicles"
    GIVE_WAY_TO_RAIL = "giveWayToRail"
    GIVE_WAY_TO_SCHOOL_CROSSING_PATROL = "giveWayToSchoolCrossingPatrol"
    GIVE_WAY_TO_TRAM = "giveWayToTram"
    PRIORITY_AT_NEXT_JUNCTION = "priorityAtNextJunction"
    PRIORITY_OVER_ONCOMING_VEHICLES = "priorityOverOncomingVehicles"
    PRIORITY_ROAD = "priorityRoad"
    STOP = "stop"
    EXTENDED = "_extended"
