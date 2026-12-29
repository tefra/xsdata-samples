from __future__ import annotations

from dataclasses import dataclass, field

from .fare_debit_ref_structure import FareDebitRefStructure
from .name_of_class_fare_product_sale_debit_ref_structure_type import (
    NameOfClassFareProductSaleDebitRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareProductSaleDebitRefStructure(FareDebitRefStructure):
    """
    Type for Reference to a FARE PRODUCT SALES DEBIT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            FareProductSaleDebitRefStructure
    """

    name_of_ref_class: NameOfClassFareProductSaleDebitRefStructureType = field(
        default=NameOfClassFareProductSaleDebitRefStructureType.FARE_PRODUCT_SALE_DEBIT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
