from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_responsibility_role_ref_structure_type import (
    NameOfClassResponsibilityRoleRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ResponsibilityRoleRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a RESPONSIBILITY ROLE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ResponsibilityRoleRefStructure
    """

    name_of_ref_class: NameOfClassResponsibilityRoleRefStructureType = field(
        default=NameOfClassResponsibilityRoleRefStructureType.RESPONSIBILITY_ROLE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
