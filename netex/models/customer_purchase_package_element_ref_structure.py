from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_customer_purchase_package_element_ref_structure_type import (
    NameOfClassCustomerPurchasePackageElementRefStructureType,
)
from .priceable_object_ref_structure import PriceableObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CustomerPurchasePackageElementRefStructure(PriceableObjectRefStructure):
    """
    Type for Reference to a CUSTOMER PURCHASE PACKAGE ELEMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            CustomerPurchasePackageElementRefStructure
    """

    name_of_ref_class: NameOfClassCustomerPurchasePackageElementRefStructureType = field(
        default=NameOfClassCustomerPurchasePackageElementRefStructureType.CUSTOMER_PURCHASE_PACKAGE_ELEMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
