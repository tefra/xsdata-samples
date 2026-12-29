from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassSaleDiscountRightRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    SaleDiscountRight.
    """

    CAPPED_DISCOUNT_RIGHT = "CappedDiscountRight"
    SALE_DISCOUNT_RIGHT = "SaleDiscountRight"
