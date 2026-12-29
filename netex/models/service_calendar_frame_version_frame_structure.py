from __future__ import annotations

from dataclasses import dataclass, field

from .common_version_frame_structure import CommonVersionFrameStructure
from .day_type_assignments_in_frame_rel_structure import (
    DayTypeAssignmentsInFrameRelStructure,
)
from .day_types_in_frame_rel_structure import DayTypesInFrameRelStructure
from .group_of_timebands_in_frame_rel_structure import (
    GroupOfTimebandsInFrameRelStructure,
)
from .operating_days_in_frame_rel_structure import (
    OperatingDaysInFrameRelStructure,
)
from .operating_periods_in_frame_rel_structure import (
    OperatingPeriodsInFrameRelStructure,
)
from .service_calendar import ServiceCalendar
from .timebands_in_frame_rel_structure import TimebandsInFrameRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServiceCalendarFrameVersionFrameStructure(CommonVersionFrameStructure):
    """
    Type for a SERVICE CALENDAR.

    Attributes:
        service_calendar:
        day_types: Reusable DAY TYPE in SERVICE CALENDAR FRAME.
        timebands: Reusable TIMEBANDs used in SERVICE CALENDAR FRAME.
        group_of_timebands: GROUPs OF TIMEBANDs in SERVICE CALENDAR
            FRAME.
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
        name = "ServiceCalendarFrame_VersionFrameStructure"

    service_calendar: ServiceCalendar | None = field(
        default=None,
        metadata={
            "name": "ServiceCalendar",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    day_types: DayTypesInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "dayTypes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    timebands: TimebandsInFrameRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    group_of_timebands: GroupOfTimebandsInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "groupOfTimebands",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    operating_days: OperatingDaysInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "operatingDays",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    operating_periods: OperatingPeriodsInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "operatingPeriods",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    day_type_assignments: DayTypeAssignmentsInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "dayTypeAssignments",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
