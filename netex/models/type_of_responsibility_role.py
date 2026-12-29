from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_responsibility_role_value_structure import (
    TypeOfResponsibilityRoleValueStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfResponsibilityRole(TypeOfResponsibilityRoleValueStructure):
    """
    Classification of a RESPONSIBILITY ROLE.

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
