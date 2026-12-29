from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_sales_offer_package_element_ref_structure_type import (
    NameOfClassSalesOfferPackageElementRefStructureType,
)
from .priceable_object_ref_structure import PriceableObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SalesOfferPackageElementRefStructure(PriceableObjectRefStructure):
    """
    Type for Reference to a SALES OFFER PACKAGE ELEMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            SalesOfferPackageElementRefStructure
    """

    name_of_ref_class: NameOfClassSalesOfferPackageElementRefStructureType = field(
        default=NameOfClassSalesOfferPackageElementRefStructureType.SALES_OFFER_PACKAGE_ELEMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
