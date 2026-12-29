from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassFareProductRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    FareProduct.
    """

    AMOUNT_OF_PRICE_UNIT_PRODUCT = "AmountOfPriceUnitProduct"
    CAPPED_DISCOUNT_RIGHT = "CappedDiscountRight"
    PREASSIGNED_FARE_PRODUCT = "PreassignedFareProduct"
    SALE_DISCOUNT_RIGHT = "SaleDiscountRight"
    SUPPLEMENT_PRODUCT = "SupplementProduct"
    THIRD_PARTY_PRODUCT = "ThirdPartyProduct"
    USAGE_DISCOUNT_RIGHT = "UsageDiscountRight"
