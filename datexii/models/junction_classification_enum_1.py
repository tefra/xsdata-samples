from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class JunctionClassificationEnum1(StrEnum):
    THREE_WAY_INTERCHANGE = "threeWayInterchange"
    INTERCHANGE = "interchange"
    MOTORWAY_CONNECTION = "motorwayConnection"
    JUNCTION = "junction"
    TEMPORARILY_JUNCTION = "temporarilyJunction"
    BORDER_CROSSING = "borderCrossing"
    JUNCTION_IN_ONE_DIRECTION = "junctionInOneDirection"
    OPERATIONAL_SERVICE_JUNCTION = "operationalServiceJunction"
    OTHER = "other"
    EXTENDED = "_extended"
