from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class ParkingOccupancyTrendEnum1(StrEnum):
    DECREASING = "decreasing"
    INCREASING = "increasing"
    STABLE = "stable"
    INCREASING_QUICKLY = "increasingQuickly"
    INCREASING_SLOWLY = "increasingSlowly"
    DECREASING_QUICKLY = "decreasingQuickly"
    DECREASING_SLOWLY = "decreasingSlowly"
    UNKNOWN = "unknown"
    OTHER = "other"
    EXTENDED = "_extended"
