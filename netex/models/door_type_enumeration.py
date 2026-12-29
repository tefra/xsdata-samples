from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class DoorTypeEnumeration(StrEnum):
    """
    Allowed values for DOOR TYPE +2.0.

    Attributes:
        HINGED_SINGLE: Single door, hinged at one side.
        HINGED_PAIR: Pair of doors, hinged at either side of ENTRANCE.
        SLIDING_SINGLE: Single door, sliding to one side.
        SLIDING_PAIR: Pair of sliding doors, sliding apart to each side.
        FOLDING_SINGLE: Single door, folding to one side.
        FOLDING_PAIR: Pair of folding doors, folding to each side.
        HINGED_RAMP: Door hinged at bottom to drop down as boarding
            ramp.
        REVOLVING: Revolving door. Which might be an obstacle for
            wheelchairs.
        OTHER: Other type of door
        NONE:
        UNKNOWN:
    """

    HINGED_SINGLE = "hingedSingle"
    HINGED_PAIR = "hingedPair"
    SLIDING_SINGLE = "slidingSingle"
    SLIDING_PAIR = "slidingPair"
    FOLDING_SINGLE = "foldingSingle"
    FOLDING_PAIR = "foldingPair"
    HINGED_RAMP = "hingedRamp"
    REVOLVING = "revolving"
    OTHER = "other"
    NONE = "none"
    UNKNOWN = "unknown"
