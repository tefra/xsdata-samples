from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_mode_of_operation_ref_structure_type import (
    NameOfClassTypeOfModeOfOperationRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfModeOfOperationRefStructure(TypeOfValueRefStructure):
    name_of_ref_class: NameOfClassTypeOfModeOfOperationRefStructureType = field(
        default=NameOfClassTypeOfModeOfOperationRefStructureType.TYPE_OF_MODE_OF_OPERATION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
