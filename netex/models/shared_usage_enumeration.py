from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class SharedUsageEnumeration(StrEnum):
    """
    Allowed values for Shared Usage.

    Attributes:
        SINGLE_USER: Only one user may use the product at a time. E.g. a
            mobile app carnet of tickets may only restricted to be used
            by the mobile device holder.
        CONCURRENT_USERS: Several users may use the same product at a
            time. E.g. a carnet of tickets may be shared with several
            users other than the purchaser.
        CONCURRENT_DESIGNATED_USERS: Several users (but only of a
            specified type of companion) may use the same product at a
            time. E.g. a mobile app carnet of tickets may be shared with
            children but not others.
    """

    SINGLE_USER = "singleUser"
    CONCURRENT_USERS = "concurrentUsers"
    CONCURRENT_DESIGNATED_USERS = "concurrentDesignatedUsers"
