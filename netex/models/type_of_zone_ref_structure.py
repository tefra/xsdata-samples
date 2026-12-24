from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_zone_ref_structure_type import (
    NameOfClassTypeOfZoneRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfZoneRefStructure(TypeOfValueRefStructure):
    name_of_ref_class: NameOfClassTypeOfZoneRefStructureType = field(
        default=NameOfClassTypeOfZoneRefStructureType.TYPE_OF_ZONE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
