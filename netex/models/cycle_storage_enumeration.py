from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class CycleStorageEnumeration(StrEnum):
    """
    Allowed value for Cycle Storage.

    Attributes:
        RACKS:
        DOCKS: +v1.2.2
        BARS:
        RAILINGS:
        CYCLE_SCHEME:
        LOCKERS: +v1.2.2
        FREESTANDING: +v1.2.2
        OTHER:
    """

    RACKS = "racks"
    DOCKS = "docks"
    BARS = "bars"
    RAILINGS = "railings"
    CYCLE_SCHEME = "cycleScheme"
    LOCKERS = "lockers"
    FREESTANDING = "freestanding"
    OTHER = "other"
