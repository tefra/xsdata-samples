from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


class TravelTimeTrendTypeEnum(StrEnum):
    DECREASING = "decreasing"
    INCREASING = "increasing"
    STABLE = "stable"
