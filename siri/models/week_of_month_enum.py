from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


class WeekOfMonthEnum(StrEnum):
    FIRST_WEEK_OF_MONTH = "firstWeekOfMonth"
    SECOND_WEEK_OF_MONTH = "secondWeekOfMonth"
    THIRD_WEEK_OF_MONTH = "thirdWeekOfMonth"
    FOURTH_WEEK_OF_MONTH = "fourthWeekOfMonth"
    FIFTH_WEEK_OF_MONTH = "fifthWeekOfMonth"
