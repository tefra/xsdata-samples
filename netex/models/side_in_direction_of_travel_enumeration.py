from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class SideInDirectionOfTravelEnumeration(StrEnum):
    """
    Allowed values for sides in direction of travel to board and alight.

    Attributes:
        LEFT:
        RIGHT:
        BOTH: In special cases the vehicle can be boarded and/or
            alighted from both sides.
        UNKNOWN: Only to be used, when there is really no value to be
            defined. The side is a rather important element to support
            PRM.
    """

    LEFT = "left"
    RIGHT = "right"
    BOTH = "both"
    UNKNOWN = "unknown"
