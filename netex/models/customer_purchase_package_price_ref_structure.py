from __future__ import annotations

from dataclasses import dataclass, field

from .fare_price_ref_structure import FarePriceRefStructure
from .name_of_class_customer_purchase_package_price_ref_structure_type import (
    NameOfClassCustomerPurchasePackagePriceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CustomerPurchasePackagePriceRefStructure(FarePriceRefStructure):
    """
    Type for Reference to a CUSTOMER PURCHASE PACKAGE PRICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            CustomerPurchasePackagePriceRefStructure
    """

    name_of_ref_class: NameOfClassCustomerPurchasePackagePriceRefStructureType = field(
        default=NameOfClassCustomerPurchasePackagePriceRefStructureType.CUSTOMER_PURCHASE_PACKAGE_PRICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
