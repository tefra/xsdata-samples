from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_responsibility_role_ref_structure_type import (
    NameOfClassTypeOfResponsibilityRoleRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfResponsibilityRoleRefStructure(TypeOfValueRefStructure):
    name_of_ref_class: NameOfClassTypeOfResponsibilityRoleRefStructureType = field(
        default=NameOfClassTypeOfResponsibilityRoleRefStructureType.TYPE_OF_RESPONSIBILITY_ROLE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
