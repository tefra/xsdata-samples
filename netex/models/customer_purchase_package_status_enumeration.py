from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class CustomerPurchasePackageStatusEnumeration(StrEnum):
    """
    Allowed values for CUSTOMER PURCHASE PACKAGE Status. +v1.1.

    Attributes:
        RESERVED: Reserved but not paid for.
        ORDERED: Purchased but not paid for.
        PAID_FOR: Paid for.
        UNUSED: Fulfilled but has not yet been used.
        ACTIVATED: Activated for use.
        PARTIALLY_USED: Partially used.
        USED: Fully used.
        ARCHIVED: Archived.
        OTHER: Other status.
    """

    RESERVED = "reserved"
    ORDERED = "ordered"
    PAID_FOR = "paidFor"
    UNUSED = "unused"
    ACTIVATED = "activated"
    PARTIALLY_USED = "partiallyUsed"
    USED = "used"
    ARCHIVED = "archived"
    OTHER = "other"
