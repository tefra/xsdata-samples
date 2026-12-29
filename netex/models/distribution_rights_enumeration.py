from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class DistributionRightsEnumeration(StrEnum):
    """
    Allowed values for DISTRIBUTION RIGHTs.

    Attributes:
        NONE:
        SELL:
        EXCHANGE:
        REFUND:
        INFORM:
        BOOK: Distributor may do a booking for the product. +v1.2.2
        PRIVATE:
        OTHER:
    """

    NONE = "none"
    SELL = "sell"
    EXCHANGE = "exchange"
    REFUND = "refund"
    INFORM = "inform"
    BOOK = "book"
    PRIVATE = "private"
    OTHER = "other"
