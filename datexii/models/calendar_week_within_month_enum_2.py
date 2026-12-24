from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.calendar_week_within_month_enum_1 import (
    CalendarWeekWithinMonthEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class CalendarWeekWithinMonthEnum2:
    class Meta:
        name = "_CalendarWeekWithinMonthEnum"

    value: CalendarWeekWithinMonthEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
