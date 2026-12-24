from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class RoadTypeEnum2(StrEnum):
    MOTORWAY = "motorway"
    TRUNK_ROAD = "trunkRoad"
    MAIN_ROAD = "mainRoad"
    OTHER = "other"
    EXTENDED = "_extended"
