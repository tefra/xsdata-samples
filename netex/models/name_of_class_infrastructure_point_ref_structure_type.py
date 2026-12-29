from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassInfrastructurePointRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    InfrastructurePoint.
    """

    RAILWAY_JUNCTION = "RailwayJunction"
    ROAD_JUNCTION = "RoadJunction"
    WIRE_JUNCTION = "WireJunction"
