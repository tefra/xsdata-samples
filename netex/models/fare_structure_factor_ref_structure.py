from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_fare_structure_factor_ref_structure_type import (
    NameOfClassFareStructureFactorRefStructureType,
)
from .priceable_object_ref_structure import PriceableObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareStructureFactorRefStructure(PriceableObjectRefStructure):
    """
    Type for Reference to a FARE STRUCTURE FACTOR.

    Attributes:
        name_of_ref_class: Automatic reference class for
            FareStructureFactorRefStructure
    """

    name_of_ref_class: NameOfClassFareStructureFactorRefStructureType = field(
        default=NameOfClassFareStructureFactorRefStructureType.FARE_STRUCTURE_FACTOR,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
