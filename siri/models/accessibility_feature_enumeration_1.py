from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


class AccessibilityFeatureEnumeration1(StrEnum):
    """
    Allowed values for a CHECK CONSTRAINT.
    """

    LIFT = "lift"
    STAIRS = "stairs"
    SERIES_OF_STAIRS = "seriesOfStairs"
    ESCALATOR = "escalator"
    TRAVELATOR = "travelator"
    RAMP = "ramp"
    SHUTTLE = "shuttle"
    BARRIER = "barrier"
    NARROW_ENTRANCE = "narrowEntrance"
    CONFINED_SPACE = "confinedSpace"
    QUEUE_MANAGEMENT = "queueManagement"
    NONE = "none"
    UNKNOWN = "unknown"
    OTHER = "other"
