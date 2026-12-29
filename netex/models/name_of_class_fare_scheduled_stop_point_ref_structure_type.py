from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassFareScheduledStopPointRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    FareScheduledStopPoint.
    """

    FARE_SCHEDULED_STOP_POINT = "FareScheduledStopPoint"
    POINT = "Point"
