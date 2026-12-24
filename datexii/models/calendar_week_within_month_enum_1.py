from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


class CalendarWeekWithinMonthEnum1(StrEnum):
    FIRST_WEEK = "firstWeek"
    SECOND_WEEK = "secondWeek"
    THIRD_WEEK = "thirdWeek"
    FOURTH_WEEK = "fourthWeek"
    FIFTH_WEEK = "fifthWeek"
    SIXTH_WEEK = "sixthWeek"
    LAST_WEEK = "lastWeek"
    EXTENDED = "_extended"
