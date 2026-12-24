from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


class TrafficAheadTypeEnum1(StrEnum):
    BUS_CROSSING = "busCrossing"
    CHILDREN = "children"
    CYCLE_ROUTE = "cycleRoute"
    LEVEL_CROSSING = "levelCrossing"
    LEVEL_CROSSING_WITH_GATE = "levelCrossingWithGate"
    PEDESTRIAN_CROSSING = "pedestrianCrossing"
    RIDING_PATH = "ridingPath"
    TRAFFIC_QUEUES = "trafficQueues"
    TRAMS_CROSSING_AHEAD = "tramsCrossingAhead"
    TWO_WAY_TRAFFIC = "twoWayTraffic"
    EXTENDED = "_extended"
