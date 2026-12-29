from __future__ import annotations

from dataclasses import dataclass, field

from .fare_price_ref_structure import FarePriceRefStructure
from .name_of_class_validable_element_price_ref_structure_type import (
    NameOfClassValidableElementPriceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ValidableElementPriceRefStructure(FarePriceRefStructure):
    """
    Type for Reference to a VALIDABLE ELEMENT PRICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ValidableElementPriceRefStructure
    """

    name_of_ref_class: NameOfClassValidableElementPriceRefStructureType = field(
        default=NameOfClassValidableElementPriceRefStructureType.VALIDABLE_ELEMENT_PRICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
