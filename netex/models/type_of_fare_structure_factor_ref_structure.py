from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_fare_structure_factor_ref_structure_type import (
    NameOfClassTypeOfFareStructureFactorRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfFareStructureFactorRefStructure(TypeOfValueRefStructure):
    """
    Type for a TYPE OF TARIFF.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfFareStructureFactorRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfFareStructureFactorRefStructureType = field(
        default=NameOfClassTypeOfFareStructureFactorRefStructureType.TYPE_OF_FARE_STRUCTURE_FACTOR,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
