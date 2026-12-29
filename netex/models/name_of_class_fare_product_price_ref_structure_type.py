from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassFareProductPriceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    FareProductPrice.
    """

    FARE_PRODUCT_PRICE = "FareProductPrice"
