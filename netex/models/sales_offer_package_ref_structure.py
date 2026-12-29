from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_sales_offer_package_ref_structure_type import (
    NameOfClassSalesOfferPackageRefStructureType,
)
from .priceable_object_ref_structure import PriceableObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SalesOfferPackageRefStructure(PriceableObjectRefStructure):
    """
    Type for Reference to a SALES OFFER PACKAGE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            SalesOfferPackageRefStructure
    """

    name_of_ref_class: NameOfClassSalesOfferPackageRefStructureType = field(
        default=NameOfClassSalesOfferPackageRefStructureType.SALES_OFFER_PACKAGE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
