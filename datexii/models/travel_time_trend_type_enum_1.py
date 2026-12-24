from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


class TravelTimeTrendTypeEnum1(StrEnum):
    DECREASING = "decreasing"
    INCREASING = "increasing"
    STABLE = "stable"
    EXTENDED = "_extended"
