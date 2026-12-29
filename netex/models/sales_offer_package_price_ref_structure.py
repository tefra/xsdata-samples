from __future__ import annotations

from dataclasses import dataclass, field

from .fare_price_ref_structure import FarePriceRefStructure
from .name_of_class_sales_offer_package_price_ref_structure_type import (
    NameOfClassSalesOfferPackagePriceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SalesOfferPackagePriceRefStructure(FarePriceRefStructure):
    """
    Type for Reference to a SALES OFFER PACKAGE PRICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            SalesOfferPackagePriceRefStructure
    """

    name_of_ref_class: NameOfClassSalesOfferPackagePriceRefStructureType = field(
        default=NameOfClassSalesOfferPackagePriceRefStructureType.SALES_OFFER_PACKAGE_PRICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
