from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


class LinearElementNatureEnum1(StrEnum):
    ROAD = "road"
    ROAD_SECTION = "roadSection"
    SLIP_ROAD = "slipRoad"
    OTHER = "other"
    EXTENDED = "_extended"
