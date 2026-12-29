from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class DiscountBasisEnumeration(StrEnum):
    """
    Allowed values for DiscountBasis.
    """

    NONE = "none"
    FREE = "free"
    DISCOUNT = "discount"
