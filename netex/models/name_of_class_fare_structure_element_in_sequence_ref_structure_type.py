from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassFareStructureElementInSequenceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    FareStructureElementInSequence.
    """

    FARE_STRUCTURE_ELEMENT_IN_SEQUENCE = "FareStructureElementInSequence"
