from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class DoorTypeEnumeration(StrEnum):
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
