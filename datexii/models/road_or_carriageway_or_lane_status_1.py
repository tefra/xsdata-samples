from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


class RoadOrCarriagewayOrLaneStatus1(StrEnum):
    CLOSED = "closed"
    DEVIATED_TO_HARD_SHOULDER = "deviatedToHardShoulder"
    DEVIATED_TO_LEFT = "deviatedToLeft"
    DEVIATED_TO_OTHER_CARRIAGEWAY = "deviatedToOtherCarriageway"
    DEVIATED_TO_RIGHT = "deviatedToRight"
    MERGED_TO_LEFT = "mergedToLeft"
    MERGED_TO_RIGHT = "mergedToRight"
    OPEN = "open"
    EXTENDED = "_extended"
