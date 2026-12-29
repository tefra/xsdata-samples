from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class RegisterBreakOfJourneyEnumeration(StrEnum):
    """
    Allowed values for Register Break of Journey.

    Attributes:
        NONE: No action needed.
        MARK_BY_STAFF: JourneyBreak must be marked by operator staff.
        MARK_BY_VALIDATOR: Journey Break must be marked by validator.
        MARK_BY_MOBILE_APP: Journey Break must be marked using mobile
            application.
        OTHER: Journey Break must be marked by other means.
    """

    NONE = "none"
    MARK_BY_STAFF = "markByStaff"
    MARK_BY_VALIDATOR = "markByValidator"
    MARK_BY_MOBILE_APP = "markByMobileApp"
    OTHER = "other"
