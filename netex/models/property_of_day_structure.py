from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from typing import ForwardRef

from xsdata.models.datatype import XmlPeriod

from .country_ref_structure import CountryRefStructure
from .crowding_enumeration import CrowdingEnumeration
from .day_event_enumeration import DayEventEnumeration
from .day_of_week_enumeration import DayOfWeekEnumeration
from .holiday_type_enumeration import HolidayTypeEnumeration
from .multilingual_string import MultilingualString
from .season_enumeration import SeasonEnumeration
from .tide_enumeration import TideEnumeration
from .week_of_month_enumeration import WeekOfMonthEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PropertyOfDayStructure:
    """
    Type for Property of Day.

    Attributes:
        name: Name of PROPERTY OF DAY.
        description: Description of PROPERTY OF DAY.
        days_of_week: Days of week Monday to Sunday, Everyday. Up to
            seven allowed. Default is Everyday.
        weeks_of_month: Week of Month. (Default is EveryWeek)
        month_of_year_or_day_of_month_or_day_of_year:
        country_ref: Reference to COUNTRY for Holiday.
        holiday_types: Type of holiday. Default is Any day.
        seasons: Seasons (Default is Perennially)
        tides: Tides. Default is All Tides.
        day_event: Events happening on day.
        crowding: Relative busyness of day.
    """

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    days_of_week: Sequence[DayOfWeekEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "DaysOfWeek",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    weeks_of_month: Sequence[WeekOfMonthEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "WeeksOfMonth",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "EveryWeek",
            "tokens": True,
        },
    )
    month_of_year_or_day_of_month_or_day_of_year: (
        PropertyOfDayStructure.MonthOfYear
        | PropertyOfDayStructure.DayOfMonth
        | PropertyOfDayStructure.DayOfYear
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "MonthOfYear",
                    "type": ForwardRef("PropertyOfDayStructure.MonthOfYear"),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "DayOfMonth",
                    "type": ForwardRef("PropertyOfDayStructure.DayOfMonth"),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "DayOfYear",
                    "type": ForwardRef("PropertyOfDayStructure.DayOfYear"),
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    country_ref: CountryRefStructure | None = field(
        default=None,
        metadata={
            "name": "CountryRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    holiday_types: Sequence[HolidayTypeEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "HolidayTypes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "AnyDay",
            "tokens": True,
        },
    )
    seasons: Sequence[SeasonEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "Seasons",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "Perennially",
            "tokens": True,
        },
    )
    tides: Sequence[TideEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "Tides",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "AllTides",
            "tokens": True,
        },
    )
    day_event: DayEventEnumeration | None = field(
        default=None,
        metadata={
            "name": "DayEvent",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    crowding: CrowdingEnumeration | None = field(
        default=None,
        metadata={
            "name": "Crowding",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )

    @dataclass(kw_only=True)
    class MonthOfYear:
        value: XmlPeriod = field()

    @dataclass(kw_only=True)
    class DayOfMonth:
        value: XmlPeriod = field()

    @dataclass(kw_only=True)
    class DayOfYear:
        value: XmlPeriod = field()
