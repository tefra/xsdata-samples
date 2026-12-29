from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlTime

from .entity_in_version_structure import VersionedChildStructure
from .fare_demand_factor_ref import FareDemandFactorRef
from .fare_scheduled_stop_point_ref import FareScheduledStopPointRef
from .scheduled_stop_point_ref import ScheduledStopPointRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class StartTimeAtStopPointVersionedChildStructure(VersionedChildStructure):
    """
    Type for START TIME AT STOP POINT.

    Attributes:
        fare_demand_factor_ref:
        scheduled_stop_point_ref:
        start_time: Time at stop at which FARE DEMAND PERIOD starts.
        end_time: Time at stop at which FARE DEMAND PERIOD ends.
        day_offset: Day Offset for end time from start time. 0= same
            day.
    """

    class Meta:
        name = "StartTimeAtStopPoint_VersionedChildStructure"

    fare_demand_factor_ref: FareDemandFactorRef | None = field(
        default=None,
        metadata={
            "name": "FareDemandFactorRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    scheduled_stop_point_ref: (
        FareScheduledStopPointRef | ScheduledStopPointRef
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "FareScheduledStopPointRef",
                    "type": FareScheduledStopPointRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ScheduledStopPointRef",
                    "type": ScheduledStopPointRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        }
    )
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
