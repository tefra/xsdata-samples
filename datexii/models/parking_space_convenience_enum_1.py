from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class ParkingSpaceConvenienceEnum1(StrEnum):
    EXTRA_SPACE_LEFT_SIDE = "extraSpaceLeftSide"
    EXTRA_SPACE_RIGHT_SIDE = "extraSpaceRightSide"
    NEARBY_PEDESTRIAN_EXIT = "nearbyPedestrianExit"
    BORDERS_MARKED = "bordersMarked"
    OTHER = "other"
    EXTENDED = "_extended"
