from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_fare_structure_element_ref_structure_type import (
    NameOfClassFareStructureElementRefStructureType,
)
from .priceable_object_ref_structure import PriceableObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareStructureElementRefStructure(PriceableObjectRefStructure):
    """
    Type for Reference to a FARE STRUCTURE ELEMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            FareStructureElementRefStructure
    """

    name_of_ref_class: NameOfClassFareStructureElementRefStructureType = field(
        default=NameOfClassFareStructureElementRefStructureType.FARE_STRUCTURE_ELEMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
