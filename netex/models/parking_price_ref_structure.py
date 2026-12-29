from __future__ import annotations

from dataclasses import dataclass, field

from .fare_price_ref_structure import FarePriceRefStructure
from .name_of_class_parking_price_ref_structure_type import (
    NameOfClassParkingPriceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ParkingPriceRefStructure(FarePriceRefStructure):
    """
    Type for Reference to a PARKING TARIFF PRICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ParkingPriceRefStructure
    """

    name_of_ref_class: NameOfClassParkingPriceRefStructureType = field(
        default=NameOfClassParkingPriceRefStructureType.PARKING_PRICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
