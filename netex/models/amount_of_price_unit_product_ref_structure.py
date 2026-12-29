from __future__ import annotations

from dataclasses import dataclass, field

from .fare_product_ref_structure import FareProductRefStructure
from .name_of_class_amount_of_price_unit_product_ref_structure_type import (
    NameOfClassAmountOfPriceUnitProductRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AmountOfPriceUnitProductRefStructure(FareProductRefStructure):
    """
    Type for Reference to an AMOUNT OF PRICE UNIT PRODUCT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            AmountOfPriceUnitProductRefStructure
    """

    name_of_ref_class: NameOfClassAmountOfPriceUnitProductRefStructureType = field(
        default=NameOfClassAmountOfPriceUnitProductRefStructureType.AMOUNT_OF_PRICE_UNIT_PRODUCT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
