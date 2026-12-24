from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_facility_ref_structure_type import (
    NameOfClassTypeOfFacilityRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfFacilityRefStructure(TypeOfValueRefStructure):
    name_of_ref_class: NameOfClassTypeOfFacilityRefStructureType = field(
        default=NameOfClassTypeOfFacilityRefStructureType.TYPE_OF_FACILITY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
