from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassTypeOfFareProductRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    TypeOfFareProduct.
    """

    TYPE_OF_ENTITY = "TypeOfEntity"
    TYPE_OF_FARE_PRODUCT = "TypeOfFareProduct"
