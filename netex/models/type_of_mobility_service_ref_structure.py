from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_mobility_service_ref_structure_type import (
    NameOfClassTypeOfMobilityServiceRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfMobilityServiceRefStructure(TypeOfValueRefStructure):
    name_of_ref_class: NameOfClassTypeOfMobilityServiceRefStructureType = field(
        default=NameOfClassTypeOfMobilityServiceRefStructureType.TYPE_OF_MOBILITY_SERVICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
