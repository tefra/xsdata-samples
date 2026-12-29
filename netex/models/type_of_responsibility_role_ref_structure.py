from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_responsibility_role_ref_structure_type import (
    NameOfClassTypeOfResponsibilityRoleRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfResponsibilityRoleRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to an TYPE OF RESPONSIBILITY ROLE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfResponsibilityRoleRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfResponsibilityRoleRefStructureType = field(
        default=NameOfClassTypeOfResponsibilityRoleRefStructureType.TYPE_OF_RESPONSIBILITY_ROLE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
