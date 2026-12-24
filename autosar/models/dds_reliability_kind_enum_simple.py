from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class DdsReliabilityKindEnumSimple(StrEnum):
    """
    :cvar BEST_EFFORT: See "RELIABILITY" chapter of DDS.
    :cvar RELIABLE: See "RELIABILITY" chapter of DDS.
    """

    BEST_EFFORT = "BEST-EFFORT"
    RELIABLE = "RELIABLE"
