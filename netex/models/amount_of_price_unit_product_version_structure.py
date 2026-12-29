from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .amount_of_price_unit_enumeration import AmountOfPriceUnitEnumeration
from .fare_product_version_structure import FareProductVersionStructure
from .price_unit_ref import PriceUnitRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AmountOfPriceUnitProductVersionStructure(FareProductVersionStructure):
    """
    Type for AMOUNT OF PRICE UNIT PRODUCT.

    Attributes:
        product_type: Classification of PREASSIGNED FARE PRODUCT. +v1.1
        price_unit_ref:
        amount: Number of units. If only one. Otherwise use TARIFF with
            FARE QUALITY FACTOR to specify a range
    """

    class Meta:
        name = "AmountOfPriceUnitProduct_VersionStructure"

    product_type: AmountOfPriceUnitEnumeration | None = field(
        default=None,
        metadata={
            "name": "ProductType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    price_unit_ref: PriceUnitRef | None = field(
        default=None,
        metadata={
            "name": "PriceUnitRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    amount: Decimal | None = field(
        default=None,
        metadata={
            "name": "Amount",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
