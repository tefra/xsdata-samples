from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_facility_ref_structure_type import (
    NameOfClassTypeOfFacilityRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfFacilityRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to a TYPE OF FACILITY.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfFacilityRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfFacilityRefStructureType = field(
        default=NameOfClassTypeOfFacilityRefStructureType.TYPE_OF_FACILITY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
