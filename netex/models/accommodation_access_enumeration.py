from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class AccommodationAccessEnumeration(StrEnum):
    """
    Allowed values for Accommodation Access.

    Attributes:
        OTHER:
        FREE_SEATING:
        RESERVATION: pti23_3
        STANDING:
    """

    OTHER = "other"
    FREE_SEATING = "freeSeating"
    RESERVATION = "reservation"
    STANDING = "standing"
