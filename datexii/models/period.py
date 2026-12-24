from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.day_week_month import DayWeekMonth
from datexii.models.multilingual_string import MultilingualString
from datexii.models.period_extension_type import PeriodExtensionType
from datexii.models.special_day import SpecialDay
from datexii.models.time_period_of_day import TimePeriodOfDay

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class Period:
    start_of_period: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "startOfPeriod",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    end_of_period: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "endOfPeriod",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    period_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "periodName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    recurring_time_period_of_day: list[TimePeriodOfDay] = field(
        default_factory=list,
        metadata={
            "name": "recurringTimePeriodOfDay",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    recurring_day_week_month_period: list[DayWeekMonth] = field(
        default_factory=list,
        metadata={
            "name": "recurringDayWeekMonthPeriod",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    recurring_special_day: list[SpecialDay] = field(
        default_factory=list,
        metadata={
            "name": "recurringSpecialDay",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    period_extension: PeriodExtensionType | None = field(
        default=None,
        metadata={
            "name": "_periodExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
