from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassTypeOfTravelDocumentRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    TypeOfTravelDocument.
    """

    TYPE_OF_ENTITY = "TypeOfEntity"
    TYPE_OF_TRAVEL_DOCUMENT = "TypeOfTravelDocument"
