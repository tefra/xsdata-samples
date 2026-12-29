from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class SpotAvailabilityStatusEnumeration(StrEnum):
    """
    Allowed values for SPOT AVAILABILITY STATUS.

    Attributes:
        FREE: Spot is available.
        HELD: Spot is temporarily held.
        EXPIRED_HELD:
        RESERVED: Spot is reserved.
        UNKNOWN: Temporarily disabled.
        OTHER:
    """

    FREE = "free"
    HELD = "held"
    EXPIRED_HELD = "expiredHeld"
    RESERVED = "reserved"
    UNKNOWN = "unknown"
    OTHER = "other"
