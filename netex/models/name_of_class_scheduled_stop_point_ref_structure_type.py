from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassScheduledStopPointRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    ScheduledStopPoint.
    """

    FARE_SCHEDULED_STOP_POINT = "FareScheduledStopPoint"
    POINT = "Point"
    SCHEDULED_STOP_POINT = "ScheduledStopPoint"
