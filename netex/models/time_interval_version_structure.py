from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration, XmlTime

from .fare_interval_version_structure import FareIntervalVersionStructure
from .time_interval_prices_rel_structure import TimeIntervalPricesRelStructure
from .time_structure_factors_rel_structure import (
    TimeStructureFactorsRelStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimeIntervalVersionStructure(FareIntervalVersionStructure):
    """
    Type for TIME INTERVAL.

    Attributes:
        start_time: Start time for TIME INTERVAL if restricted to a
            specific time.
        end_time: End value for TIME INTERVAL.
        day_offset: Day Offset for end time from start time. 0= same
            day.
        duration: MaximumDuration for TIME INTERVAL.
        minimum_duration: Minimum Duration for TIME INTERVAL. +v1.1
        prices: PRICEs of TIME INTERVAL.
        time_structure_factors: TIME STRUCTURE FACTORs associated with
            this element.
    """

    class Meta:
        name = "TimeInterval_VersionStructure"

    start_time: XmlTime | None = field(
        default=None,
        metadata={
            "name": "StartTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    end_time: XmlTime | None = field(
        default=None,
        metadata={
            "name": "EndTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    day_offset: int | None = field(
        default=None,
        metadata={
            "name": "DayOffset",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "0",
        },
    )
    duration: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "Duration",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    minimum_duration: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MinimumDuration",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    prices: TimeIntervalPricesRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    time_structure_factors: TimeStructureFactorsRelStructure | None = field(
        default=None,
        metadata={
            "name": "timeStructureFactors",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
