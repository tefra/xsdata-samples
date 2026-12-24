from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_customer_purchase_package_ref_structure_type import (
    NameOfClassCustomerPurchasePackageRefStructureType,
)
from .priceable_object_ref_structure import PriceableObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CustomerPurchasePackageRefStructure(PriceableObjectRefStructure):
    name_of_ref_class: NameOfClassCustomerPurchasePackageRefStructureType = field(
        default=NameOfClassCustomerPurchasePackageRefStructureType.CUSTOMER_PURCHASE_PACKAGE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
