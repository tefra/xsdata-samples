from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


class TimePrecisionEnum1(StrEnum):
    TENTHS_OF_SECOND = "tenthsOfSecond"
    SECOND = "second"
    MINUTE = "minute"
    QUARTER_HOUR = "quarterHour"
    HALF_HOUR = "halfHour"
    HOUR = "hour"
    EXTENDED = "_extended"
