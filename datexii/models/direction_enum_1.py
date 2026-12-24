from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


class DirectionEnum1(StrEnum):
    ALIGNED = "aligned"
    ALL_DIRECTIONS = "allDirections"
    ANTICLOCKWISE = "anticlockwise"
    BOTH_WAYS = "bothWays"
    CLOCKWISE = "clockwise"
    INNER_RING = "innerRing"
    OUTER_RING = "outerRing"
    EAST_BOUND = "eastBound"
    NORTH_BOUND = "northBound"
    NORTH_EAST_BOUND = "northEastBound"
    NORTH_WEST_BOUND = "northWestBound"
    SOUTH_BOUND = "southBound"
    SOUTH_EAST_BOUND = "southEastBound"
    SOUTH_WEST_BOUND = "southWestBound"
    WEST_BOUND = "westBound"
    INBOUND_TOWARDS_TOWN = "inboundTowardsTown"
    OUTBOUND_FROM_TOWN = "outboundFromTown"
    OPPOSITE = "opposite"
    UNKNOWN = "unknown"
    OTHER = "other"
    EXTENDED = "_extended"
