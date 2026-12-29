from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration, XmlTime

from .headway_interval_structure import HeadwayIntervalStructure
from .passing_time_view_structure import PassingTimeViewStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimetabledPassingTimeViewStructure(PassingTimeViewStructure):
    """
    Type for Simplified TIMETABLED PASSING TIME.

    Attributes:
        arrival_time: Timetabled Arrival time.
        arrival_day_offset: Arrival Day Offset from Start of Journey.
        departure_time: Timetabled departure time.
        departure_day_offset: Number of days after the starting
            departure time of the journey if not same calendar day.
            Default is 0 for same day.
        waiting_time: Timetabled waiting interval.
        headway: Frequency of service.
    """

    class Meta:
        name = "TimetabledPassingTime_ViewStructure"

    arrival_time: XmlTime | None = field(
        default=None,
        metadata={
            "name": "ArrivalTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    arrival_day_offset: int | None = field(
        default=None,
        metadata={
            "name": "ArrivalDayOffset",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    departure_time: XmlTime | None = field(
        default=None,
        metadata={
            "name": "DepartureTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    departure_day_offset: int | None = field(
        default=None,
        metadata={
            "name": "DepartureDayOffset",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "0",
        },
    )
    waiting_time: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "WaitingTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    headway: HeadwayIntervalStructure | None = field(
        default=None,
        metadata={
            "name": "Headway",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
