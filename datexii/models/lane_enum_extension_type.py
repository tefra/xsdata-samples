from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


class LaneEnumExtensionType(StrEnum):
    ADVISORY_CYCLE_LANE = "advisoryCycleLane"
    BRIDLE_PATH = "bridlePath"
    BUS_AND_CYCLE_LANE = "busAndCycleLane"
    FOOT_AND_CYCLE_PATH = "footAndCyclePath"
    GUIDED_BUS_WAY = "guidedBusWay"
    TAXI_LANE = "taxiLane"
    TAXI_RANK = "taxiRank"
    TOLL_LANE = "tollLane"
    TROLLEY_BUS_LANE = "trolleyBusLane"
