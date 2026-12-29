from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDate, XmlDuration, XmlTime

from .day_type_assignments_rel_structure import DayTypeAssignmentsRelStructure
from .entity_in_version_structure import (
    DataManagedObjectStructure,
    DayTypesRelStructure,
    OperatingDaysRelStructure,
    TimebandsRelStructure,
)
from .multilingual_string import MultilingualString
from .operating_periods_rel_structure import OperatingPeriodsRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServiceCalendarVersionStructure(DataManagedObjectStructure):
    """
    Type for a SERVICE CALENDAR.

    Attributes:
        name: Name of SERVICE CALENDAR.
        short_name: Short Name of SERVICE CALENDAR.
        from_date: Start date of Calendar.
        to_date: End date of SERVICE CALENDAR. Date is INCLUSIVE.
        earliest_time: Earliest time that day starts. Default is 00:00
        day_length: Length of day. Used to work out latest time that day
            runs to. Default is 24hourse.
        day_types: Reusable DAY TYPE used in calendar.
        timebands: Reusable Time bands used in calendar.
        operating_days: Days found in Calendar between start and end
            date. Dates must fall between the start and end date of the
            calendar. There is a day for every date in the calendar
            validity period. Days do not have to be explicitly declared
            if there is no additional information.
        operating_periods: OPERATING PERIODs belonging to calendar.
            Named periods. Must fall within the overall validity period
            of the calendar.
        day_type_assignments: Assignments of DAY TYPEs to specific
            OPERATING DAYs. The same DAY TYPE may be assigned to
            multiple Operating dates, and vice versa.
    """

    class Meta:
        name = "ServiceCalendar_VersionStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    short_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "ShortName",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    from_date: XmlDate | None = field(
        default=None,
        metadata={
            "name": "FromDate",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    to_date: XmlDate | None = field(
        default=None,
        metadata={
            "name": "ToDate",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    earliest_time: XmlTime | None = field(
        default=None,
        metadata={
            "name": "EarliestTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "00:00:00",
        },
    )
    day_length: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "DayLength",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "PT24H",
        },
    )
    day_types: DayTypesRelStructure | None = field(
        default=None,
        metadata={
            "name": "dayTypes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    timebands: TimebandsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    operating_days: OperatingDaysRelStructure | None = field(
        default=None,
        metadata={
            "name": "operatingDays",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    operating_periods: OperatingPeriodsRelStructure | None = field(
        default=None,
        metadata={
            "name": "operatingPeriods",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    day_type_assignments: DayTypeAssignmentsRelStructure | None = field(
        default=None,
        metadata={
            "name": "dayTypeAssignments",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
