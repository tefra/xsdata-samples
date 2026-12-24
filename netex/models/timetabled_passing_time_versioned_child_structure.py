from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration, XmlTime

from .headway_interval_structure import HeadwayIntervalStructure
from .occupancy_view_rel_structure import OccupancyViewRelStructure
from .passing_time_versioned_child_structure import (
    PassingTimeVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimetabledPassingTimeVersionedChildStructure(
    PassingTimeVersionedChildStructure
):
    class Meta:
        name = "TimetabledPassingTime_VersionedChildStructure"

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
            "empty_value": "0",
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
    latest_arrival_time: XmlTime | None = field(
        default=None,
        metadata={
            "name": "LatestArrivalTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    latest_arrival_day_offset: int | None = field(
        default=None,
        metadata={
            "name": "LatestArrivalDayOffset",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "0",
        },
    )
    earliest_departure_time: XmlTime | None = field(
        default=None,
        metadata={
            "name": "EarliestDepartureTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    earliest_departure_day_offset: int | None = field(
        default=None,
        metadata={
            "name": "EarliestDepartureDayOffset",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "0",
        },
    )
    occupancies: OccupancyViewRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
