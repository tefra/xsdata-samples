from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassServiceAccessRightRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    ServiceAccessRight.
    """

    AMOUNT_OF_PRICE_UNIT_PRODUCT = "AmountOfPriceUnitProduct"
    CAPPED_DISCOUNT_RIGHT = "CappedDiscountRight"
    ENTITLEMENT_PRODUCT = "EntitlementProduct"
    PREASSIGNED_FARE_PRODUCT = "PreassignedFareProduct"
    SALE_DISCOUNT_RIGHT = "SaleDiscountRight"
    SERVICE_ACCESS_RIGHT = "ServiceAccessRight"
    SUPPLEMENT_PRODUCT = "SupplementProduct"
    THIRD_PARTY_PRODUCT = "ThirdPartyProduct"
    USAGE_DISCOUNT_RIGHT = "UsageDiscountRight"
