from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.day_enum_2 import DayEnum2
from datexii.models.day_week_month_extension_type import (
    DayWeekMonthExtensionType,
)
from datexii.models.month_of_year_enum_2 import MonthOfYearEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class DayWeekMonth:
    applicable_day: list[DayEnum2] = field(
        default_factory=list,
        metadata={
            "name": "applicableDay",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
            "max_occurs": 7,
        },
    )
    applicable_month: list[MonthOfYearEnum2] = field(
        default_factory=list,
        metadata={
            "name": "applicableMonth",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
            "max_occurs": 12,
        },
    )
    day_week_month_extension: DayWeekMonthExtensionType | None = field(
        default=None,
        metadata={
            "name": "_dayWeekMonthExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
