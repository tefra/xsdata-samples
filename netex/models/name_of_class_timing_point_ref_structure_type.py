from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassTimingPointRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    TimingPoint.
    """

    BORDER_POINT = "BorderPoint"
    FARE_SCHEDULED_STOP_POINT = "FareScheduledStopPoint"
    GARAGE_POINT = "GaragePoint"
    PARKING_POINT = "ParkingPoint"
    POINT = "Point"
    RELIEF_POINT = "ReliefPoint"
    SCHEDULED_STOP_POINT = "ScheduledStopPoint"
    TIMING_POINT = "TimingPoint"
