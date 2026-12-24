from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


class RoadTypeEnum1(StrEnum):
    EXPRESS_ROAD = "expressRoad"
    INSIDE_BUILT_UP_AREAS = "insideBuiltUpAreas"
    MOTORWAY = "motorway"
    OUTSIDE_BUILT_UP_AREAS = "outsideBuiltUpAreas"
    EXTENDED = "_extended"
