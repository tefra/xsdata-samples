from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class DepositPolicyEnumeration(StrEnum):
    """
    Allowed values for DepositPolicy. +v1.1.2.

    Attributes:
        NONE: No deposit required.
        DEPOSIT_TAKEN: Deposit charged and later refunded.
        DEPOSIT_BLOCKED: Deposit amount blocked on card but not
            subtracted.
        OTHER: Other policy.
    """

    NONE = "none"
    DEPOSIT_TAKEN = "depositTaken"
    DEPOSIT_BLOCKED = "depositBlocked"
    OTHER = "other"
