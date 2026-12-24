from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


class SpecialDayTypeEnum1(StrEnum):
    DAY_BEFORE_PUBLIC_HOLIDAY = "dayBeforePublicHoliday"
    PUBLIC_HOLIDAY = "publicHoliday"
    DAY_FOLLOWING_PUBLIC_HOLIDAY = "dayFollowingPublicHoliday"
    LONG_WEEKEND_DAY = "longWeekendDay"
    IN_LIEU_OF_PUBLIC_HOLIDAY = "inLieuOfPublicHoliday"
    SCHOOL_DAY = "schoolDay"
    SCHOOL_HOLIDAYS = "schoolHolidays"
    PUBLIC_EVENT_DAY = "publicEventDay"
    OTHER = "other"
    EXTENDED = "_extended"
