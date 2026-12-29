from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassFareStructureElementRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    FareStructureElement.
    """

    FARE_STRUCTURE_ELEMENT = "FareStructureElement"
