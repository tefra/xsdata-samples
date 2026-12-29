from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class EntranceTurningSpacePositionEnumeration(StrEnum):
    """
    Allowed values for the positions of a turning space for an Entrance.
    """

    NONE = "none"
    OUTSIDE = "outside"
    INSIDE = "inside"
    INSIDE_AND_OUTSIDE = "insideAndOutside"
