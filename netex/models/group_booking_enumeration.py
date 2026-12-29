from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class GroupBookingEnumeration(StrEnum):
    """
    Allowed values for Group Booking.
    """

    GROUPS_ALLOWED = "groupsAllowed"
    GROUPS_NOT_ALLOWED = "groupsNotAllowed"
    GROUPS_ALLOWED_WITH_RESERVATION = "groupsAllowedWithReservation"
    GROUP_BOOKINGS_RESTRICTED = "groupBookingsRestricted"
    UNKNOWN = "unknown"
