from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


class OpenlrFormOfWayEnum1(StrEnum):
    UNDEFINED = "undefined"
    MOTORWAY = "motorway"
    MULTIPLE_CARRIAGEWAY = "multipleCarriageway"
    SINGLE_CARRIAGEWAY = "singleCarriageway"
    ROUNDABOUT = "roundabout"
    SLIP_ROAD = "slipRoad"
    TRAFFIC_SQUARE = "trafficSquare"
    OTHER = "other"
    EXTENDED = "_extended"
