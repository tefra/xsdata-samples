from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class AccountStatusTypeEnumeration(StrEnum):
    """
    Allowed values for Account Status.

    Attributes:
        UNUSED:
        UNVERIFIED: Not yet verified. +v1.2.2
        ACTIVE:
        DORMANT:
        SUSPENDED: Temporarily disabled.
        ARCHIVED:
        CLOSED:
    """

    UNUSED = "unused"
    UNVERIFIED = "unverified"
    ACTIVE = "active"
    DORMANT = "dormant"
    SUSPENDED = "suspended"
    ARCHIVED = "archived"
    CLOSED = "closed"
