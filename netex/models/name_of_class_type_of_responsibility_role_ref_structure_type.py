from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassTypeOfResponsibilityRoleRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    TypeOfResponsibilityRole.
    """

    TYPE_OF_ENTITY = "TypeOfEntity"
    TYPE_OF_RESPONSIBILITY_ROLE = "TypeOfResponsibilityRole"
