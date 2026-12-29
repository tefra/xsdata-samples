from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_fare_table_ref_structure_type import (
    NameOfClassTypeOfFareTableRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfFareTableRefStructure(TypeOfValueRefStructure):
    """
    Type for Reference to a TYPE OF FARE TABLE. +v1.1.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfFareTableRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfFareTableRefStructureType = field(
        default=NameOfClassTypeOfFareTableRefStructureType.TYPE_OF_FARE_TABLE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
