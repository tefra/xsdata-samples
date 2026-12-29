from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class SuspensionPolicyEnumeration(StrEnum):
    """
    Allowed values for Suspension Policy.

    Attributes:
        NONE: Suspension not allowed.
        FOR_CERTIFIED_ILLNESS: Suspension allowed for illness.
        FOR_PARENTAL_LEAVE: Suspension allowed for parental leave.
        FOR_HOLIDAY: Suspension allowed for holiday.
        FOR_ANY_REASON: Suspension allowed for any reason.
    """

    NONE = "none"
    FOR_CERTIFIED_ILLNESS = "forCertifiedIllness"
    FOR_PARENTAL_LEAVE = "forParentalLeave"
    FOR_HOLIDAY = "forHoliday"
    FOR_ANY_REASON = "forAnyReason"
