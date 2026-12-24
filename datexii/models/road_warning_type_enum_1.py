from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


class RoadWarningTypeEnum1(StrEnum):
    ACCIDENT = "accident"
    BEND_TO_LEFT = "bendToLeft"
    BEND_TO_RIGHT = "bendToRight"
    CROSSROADS_WITH_PRIORITY_FROM_RIGHT = "crossroadsWithPriorityFromRight"
    DOUBLE_BEND_FIRST_TO_LEFT = "doubleBendFirstToLeft"
    DOUBLE_BEND_FIRST_TO_RIGHT = "doubleBendFirstToRight"
    LATERAL_STEP = "lateralStep"
    OBSTACLE_ON_THE_ROAD = "obstacleOnTheRoad"
    ROAD_DIP = "roadDip"
    ROAD_HUMP = "roadHump"
    ROAD_NARROWS_BOTH_SIDES = "roadNarrowsBothSides"
    ROAD_NARROWS_LEFT = "roadNarrowsLeft"
    ROAD_NARROWS_RIGHT = "roadNarrowsRight"
    ROAD_WORKS = "roadWorks"
    ROUNDABOUT_ANTI_CLOCKWISE = "roundaboutAntiClockwise"
    ROUNDABOUT_CLOCKWISE = "roundaboutClockwise"
    SLIPPERY_ROAD = "slipperyRoad"
    SWING_BRIDGE = "swingBridge"
    LIGHT_SIGNALS = "lightSignals"
    UNEVEN_ROAD = "unevenRoad"
    EXTENDED = "_extended"
