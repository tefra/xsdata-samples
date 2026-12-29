from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class SafetyEdgeEnumeration(StrEnum):
    """
    Allowed values for Sides of Safety Edge.
    """

    NONE = "none"
    ONE_SIDE = "oneSide"
    BOTH_SIDES = "bothSides"
