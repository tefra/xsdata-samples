from __future__ import annotations

from dataclasses import dataclass, field

from .fare_product_ref_structure import FareProductRefStructure
from .name_of_class_sale_discount_right_ref_structure_type import (
    NameOfClassSaleDiscountRightRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SaleDiscountRightRefStructure(FareProductRefStructure):
    """
    Type for Reference to a SALES DISCOUNT RIGHT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            SaleDiscountRightRefStructure
    """

    name_of_ref_class: NameOfClassSaleDiscountRightRefStructureType = field(
        default=NameOfClassSaleDiscountRightRefStructureType.SALE_DISCOUNT_RIGHT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
