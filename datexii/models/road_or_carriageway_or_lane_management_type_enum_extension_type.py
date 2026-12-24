from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


class RoadOrCarriagewayOrLaneManagementTypeEnumExtensionType(StrEnum):
    CREATE_ONE_DIRECTION_WAY = "createOneDirectionWay"
    CREATE_TWO_DIRECTION_WAY = "createTwoDirectionWay"
    LANE_IN_OPERATION = "laneInOperation"
    LANE_MOVED = "laneMoved"
    LANE_NOT_IN_OPERATION = "laneNotInOperation"
    LANE_RESTRICTION_IN_OPERATION = "laneRestrictionInOperation"
    PARKING_PROHIBITION_IN_OPERATION = "parkingProhibitionInOperation"
    REVERSE_TRAFFIC_DIRECTION = "reverseTrafficDirection"
    WAITING_PROHIBITION_IN_OPERATION = "waitingProhibitionInOperation"
