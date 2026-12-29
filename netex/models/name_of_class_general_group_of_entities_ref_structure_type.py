from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassGeneralGroupOfEntitiesRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    GeneralGroupOfEntities.
    """

    GENERAL_GROUP_OF_ENTITIES = "GeneralGroupOfEntities"
