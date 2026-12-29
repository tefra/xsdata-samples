from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class StairRampEnumeration(StrEnum):
    """
    Allowed values for the stair ramp.

    Attributes:
        NONE:
        BICYCLE: A narrow ramp on the side, designed to push a bicycle.
        LUGGAGE: A ramp on the side, designed to roll a suitcase.
        STROLLER: A pair of ramps with steps in between, intended for
            pushing a stroller.
        OTHER: Another type of handrail included in the staircase
            itself.
        UNKNOWN:
    """

    NONE = "none"
    BICYCLE = "bicycle"
    LUGGAGE = "luggage"
    STROLLER = "stroller"
    OTHER = "other"
    UNKNOWN = "unknown"
