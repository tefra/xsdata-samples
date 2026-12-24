from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_usage_parameter_ref_structure_type import (
    NameOfClassTypeOfUsageParameterRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfUsageParameterRefStructure(TypeOfValueRefStructure):
    name_of_ref_class: NameOfClassTypeOfUsageParameterRefStructureType = field(
        default=NameOfClassTypeOfUsageParameterRefStructureType.TYPE_OF_USAGE_PARAMETER,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
