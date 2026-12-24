from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


class RoadOrCarriagewayOrLaneLayoutType1(StrEnum):
    CARRIAGEWAY = "carriageway"
    LANE = "lane"
    ROAD = "road"
    EXTENDED = "_extended"
