from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_sales_offer_package_ref_structure_type import (
    NameOfClassTypeOfSalesOfferPackageRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfSalesOfferPackageRefStructure(TypeOfValueRefStructure):
    """
    Type for Reference to a TYPE OF SALES OFFER PACKAGE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfSalesOfferPackageRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfSalesOfferPackageRefStructureType = field(
        default=NameOfClassTypeOfSalesOfferPackageRefStructureType.TYPE_OF_SALES_OFFER_PACKAGE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
