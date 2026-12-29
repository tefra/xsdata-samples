from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class AmountOfPriceUnitEnumeration(StrEnum):
    """
    Allowed values for AMOUNT OF PRICE UNIT enumeration +v1.1.
    """

    TRIP_CARNET = "tripCarnet"
    PASS_CARNET = "passCarnet"
    UNIT_COUPON = "unitCoupon"
    STORED_VALUE = "storedValue"
    OTHER = "other"
