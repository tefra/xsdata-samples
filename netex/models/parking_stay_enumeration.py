from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class ParkingStayEnumeration(StrEnum):
    """
    Allowed values for PARKING Stay Term types.
    """

    SHORT_STAY = "shortStay"
    MID_TERM = "midTerm"
    LONG_TERM = "longTerm"
    DROPOFF = "dropoff"
    UNLIMITED = "unlimited"
    OTHER = "other"
    ALL = "all"
