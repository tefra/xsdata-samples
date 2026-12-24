from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


class TimeMeaningEnum1(StrEnum):
    BEGIN_TIME = "beginTime"
    END_TIME = "endTime"
    MIDDLE_TIME = "middleTime"
    EXTENDED = "_extended"
