from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class SubscriptionTermTypeEnumeration(StrEnum):
    """
    Allowed values for Billing Policy.

    Attributes:
        FIXED: Subscription must be for a fixed term.
        VARIABLE: Subscription can be for an arbitrary term,
        OPEN_ENDED: Subscription term is open ended.
    """

    FIXED = "fixed"
    VARIABLE = "variable"
    OPEN_ENDED = "openEnded"
