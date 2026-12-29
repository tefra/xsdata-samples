from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassLinkRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    Link.
    """

    ACTIVATION_LINK = "ActivationLink"
    DECK_PATH_LINK = "DeckPathLink"
    OFF_SITE_PATH_LINK = "OffSitePathLink"
    PATH_LINK = "PathLink"
    RAILWAY_ELEMENT = "RailwayElement"
    ROAD_ELEMENT = "RoadElement"
    ROUTE_LINK = "RouteLink"
    SERVICE_LINK = "ServiceLink"
    SITE_PATH_LINK = "SitePathLink"
    TIMING_LINK = "TimingLink"
    VEHICLE_MEETING_LINK = "VehicleMeetingLink"
    WIRE_ELEMENT = "WireElement"
