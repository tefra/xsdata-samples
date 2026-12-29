from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDate, XmlDuration, XmlTime

from .derived_view_structure import DerivedViewStructure
from .multilingual_string import MultilingualString
from .private_code import PrivateCode
from .service_calendar_ref import ServiceCalendarRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OperatingDayDerivedViewStructure(DerivedViewStructure):
    """
    Type for an OPERATING DAY VIEW.

    Attributes:
        calendar_date: Actual Date of OPERATING DAY. Unique within
            SERVICE CALENDAR.
        service_calendar_ref: Reference to parent SERVICE CALENDAR. If
            given by context, does not need to be given.
        name: Name of OPERATING DAY.
        short_name: Short name of OPERATING DAY.
        day_number: Day Number if different from Id.
        private_code: DEPRECATED - use privateCodes. -v2.0
        earliest_time: Earliest time that day starts.
        day_length: Length of day. Used to work out Latest time that day
            runs to.
    """

    class Meta:
        name = "OperatingDay_DerivedViewStructure"

    calendar_date: XmlDate = field(
        metadata={
            "name": "CalendarDate",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    service_calendar_ref: ServiceCalendarRef | None = field(
        default=None,
        metadata={
            "name": "ServiceCalendarRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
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
    day_number: int | None = field(
        default=None,
        metadata={
            "name": "DayNumber",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    private_code: PrivateCode | None = field(
        default=None,
        metadata={
            "name": "PrivateCode",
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
        },
    )
    day_length: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "DayLength",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
