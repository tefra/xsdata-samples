from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassTypeOfFlexibleServiceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    TypeOfFlexibleService.
    """

    TYPE_OF_ENTITY = "TypeOfEntity"
    TYPE_OF_FLEXIBLE_SERVICE = "TypeOfFlexibleService"
