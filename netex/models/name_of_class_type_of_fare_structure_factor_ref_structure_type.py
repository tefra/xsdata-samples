from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassTypeOfFareStructureFactorRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    TypeOfFareStructureFactor.
    """

    TYPE_OF_ENTITY = "TypeOfEntity"
    TYPE_OF_FARE_STRUCTURE_FACTOR = "TypeOfFareStructureFactor"
