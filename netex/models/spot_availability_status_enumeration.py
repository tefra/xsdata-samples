from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class SpotAvailabilityStatusEnumeration(StrEnum):
    FREE = "free"
    HELD = "held"
    EXPIRED_HELD = "expiredHeld"
    RESERVED = "reserved"
    UNKNOWN = "unknown"
    OTHER = "other"
