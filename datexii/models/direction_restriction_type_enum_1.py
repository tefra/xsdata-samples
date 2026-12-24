from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


class DirectionRestrictionTypeEnum1(StrEnum):
    AHEAD_ONLY = "aheadOnly"
    KEEP_LEFT = "keepLeft"
    KEEP_RIGHT = "keepRight"
    NO_LEFT_TURN = "noLeftTurn"
    NO_REVERSING = "noReversing"
    NO_RIGHT_TURN = "noRightTurn"
    NO_THROUGH_ROAD = "noThroughRoad"
    NO_UTURN = "noUTurn"
    ONE_WAY_TRAFFIC = "oneWayTraffic"
    PASS_EITHER_SIDE = "passEitherSide"
    ROUNDABOUT = "roundabout"
    STRAIGHT_AHEAD_OR_TURN_LEFT = "straightAheadOrTurnLeft"
    STRAIGHT_AHEAD_OR_TURN_RIGHT = "straightAheadOrTurnRight"
    TURN_LEFT = "turnLeft"
    TURN_LEFT_AHEAD = "turnLeftAhead"
    TURN_LEFT_OR_TURN_RIGHT = "turnLeftOrTurnRight"
    TURN_RIGHT = "turnRight"
    TURN_RIGHT_AHEAD = "turnRightAhead"
    EXTENDED = "_extended"
