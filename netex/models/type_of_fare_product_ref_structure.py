from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_fare_product_ref_structure_type import (
    NameOfClassTypeOfFareProductRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfFareProductRefStructure(TypeOfValueRefStructure):
    """
    Type for Reference to a TYPE OF FARE PRODUCT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfFareProductRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfFareProductRefStructureType = field(
        default=NameOfClassTypeOfFareProductRefStructureType.TYPE_OF_FARE_PRODUCT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
