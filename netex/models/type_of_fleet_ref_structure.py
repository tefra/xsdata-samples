from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_fleet_ref_structure_type import (
    NameOfClassTypeOfFleetRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfFleetRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to a TYPE OF FLEET.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfFleetRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfFleetRefStructureType = field(
        default=NameOfClassTypeOfFleetRefStructureType.TYPE_OF_FLEET,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
