from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassPointRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    Point.
    """

    ACTIVATION_POINT = "ActivationPoint"
    BEACON_POINT = "BeaconPoint"
    BORDER_POINT = "BorderPoint"
    DECK_PATH_JUNCTION = "DeckPathJunction"
    FARE_SCHEDULED_STOP_POINT = "FareScheduledStopPoint"
    GARAGE_POINT = "GaragePoint"
    PARKING_POINT = "ParkingPoint"
    PATH_JUNCTION = "PathJunction"
    POINT = "Point"
    POINT_ON_LINK = "PointOnLink"
    RAILWAY_JUNCTION = "RailwayJunction"
    RELIEF_POINT = "ReliefPoint"
    ROAD_JUNCTION = "RoadJunction"
    ROUTE_POINT = "RoutePoint"
    SCHEDULED_STOP_POINT = "ScheduledStopPoint"
    SITE_PATH_JUNCTION = "SitePathJunction"
    TIMING_POINT = "TimingPoint"
    TRAFFIC_CONTROL_POINT = "TrafficControlPoint"
    VEHICLE_MEETING_POINT = "VehicleMeetingPoint"
    WIRE_JUNCTION = "WireJunction"
