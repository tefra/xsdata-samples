from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class AccessFeatureEnumeration(StrEnum):
    """
    Allowed values for an access feature.
    """

    LIFT = "lift"
    ESCALATOR = "escalator"
    FREIGHT_ELEVATOR = "freightElevator"
    TRAVELATOR = "travelator"
    RAMP = "ramp"
    STAIRS = "stairs"
    SERIES_OF_STAIRS = "seriesOfStairs"
    LADDER = "ladder"
    SHUTTLE = "shuttle"
    CROSSING = "crossing"
    BARRIER = "barrier"
    NARROW_ENTRANCE = "narrowEntrance"
    HALL = "hall"
    CONCOURSE = "concourse"
    CONFINED_SPACE = "confinedSpace"
    QUEUE_MANAGEMENT = "queueManagement"
    NONE = "none"
    UNKNOWN = "unknown"
    OTHER = "other"
    OPEN_SPACE = "openSpace"
    STREET = "street"
    PAVEMENT = "pavement"
    FOOTPATH = "footpath"
    PASSAGE = "passage"
