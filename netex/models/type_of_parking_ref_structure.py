from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_parking_ref_structure_type import (
    NameOfClassTypeOfParkingRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfParkingRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to a TYPE OF PARKING.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfParkingRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfParkingRefStructureType = field(
        default=NameOfClassTypeOfParkingRefStructureType.TYPE_OF_PARKING,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
