from __future__ import annotations

from dataclasses import dataclass, field

from .amount_of_price_unit_product_version_structure import (
    AmountOfPriceUnitProductVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AmountOfPriceUnitProduct(AmountOfPriceUnitProductVersionStructure):
    """
    A FARE PRODUCT consisting in a stored value of PRICE UNITs: an amount
    of money on an electronic purse, amount of units on a value card etc.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
