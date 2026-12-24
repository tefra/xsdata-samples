from __future__ import annotations

from dataclasses import dataclass, field

from .fare_price_ref_structure import FarePriceRefStructure
from .name_of_class_fare_structure_element_price_ref_structure_type import (
    NameOfClassFareStructureElementPriceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareStructureElementPriceRefStructure(FarePriceRefStructure):
    name_of_ref_class: NameOfClassFareStructureElementPriceRefStructureType = field(
        default=NameOfClassFareStructureElementPriceRefStructureType.FARE_STRUCTURE_ELEMENT_PRICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
