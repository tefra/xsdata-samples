from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassRoutePointRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    RoutePoint.
    """

    BORDER_POINT = "BorderPoint"
    FARE_SCHEDULED_STOP_POINT = "FareScheduledStopPoint"
    GARAGE_POINT = "GaragePoint"
    PARKING_POINT = "ParkingPoint"
    POINT = "Point"
    RELIEF_POINT = "ReliefPoint"
    ROUTE_POINT = "RoutePoint"
    SCHEDULED_STOP_POINT = "ScheduledStopPoint"
    TIMING_POINT = "TimingPoint"
