from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/commonExtension"


class ApplicableDaysWithinMonthEnum1(StrEnum):
    DAYS_FROM_ONE_TO_FIFTEEN = "daysFromOneToFifteen"
    DAYS_FROM_SIXTEEN_TO_THIRTY_ONE = "daysFromSixteenToThirtyOne"
    EVEN_DAY = "evenDay"
    ODD_DAY = "oddDay"
    EXTENDED = "_extended"
