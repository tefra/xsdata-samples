from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassFulfilmentMethodPriceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    FulfilmentMethodPrice.
    """

    FULFILMENT_METHOD_PRICE = "FulfilmentMethodPrice"
