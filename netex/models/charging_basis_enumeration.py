from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class ChargingBasisEnumeration(StrEnum):
    """
    Allowed values for TariffBasis.
    """

    NORMAL_FARE = "normalFare"
    DISCOUNTED = "discounted"
    FREE = "free"
    VARIOUS = "various"
    ANY = "any"
