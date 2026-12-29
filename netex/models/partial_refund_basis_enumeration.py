from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class PartialRefundBasisEnumeration(StrEnum):
    """
    Allowed values for Refund Basis.

    Attributes:
        UNUSED_DAYS: Refund is given for any unused days.
        UNUSED_WEEKS: Refund is given for any unused weeks
        UNUSED_MONTHS: Refund is given for any unused months
        UNUSED_SEMESTERS:
        OTHER: Other basis.
    """

    UNUSED_DAYS = "unusedDays"
    UNUSED_WEEKS = "unusedWeeks"
    UNUSED_MONTHS = "unusedMonths"
    UNUSED_SEMESTERS = "unusedSemesters"
    OTHER = "other"
