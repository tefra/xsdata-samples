from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.calendar_week_within_month_enum_2 import (
    CalendarWeekWithinMonthEnum2,
)
from datexii.models.day_week_month import DayWeekMonth
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class CalendarWeekWithinMonth(DayWeekMonth):
    applicable_calender_week_within_month: list[
        CalendarWeekWithinMonthEnum2
    ] = field(
        default_factory=list,
        metadata={
            "name": "applicableCalenderWeekWithinMonth",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
            "min_occurs": 1,
            "max_occurs": 6,
        },
    )
    calendar_week_within_month_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_calendarWeekWithinMonthExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
