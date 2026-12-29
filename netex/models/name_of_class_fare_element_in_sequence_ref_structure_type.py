from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassFareElementInSequenceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    FareElementInSequence.
    """

    ACCESS_RIGHT_IN_PRODUCT = "AccessRightInProduct"
    CONTROLLABLE_ELEMENT_IN_SEQUENCE = "ControllableElementInSequence"
    FARE_ELEMENT_IN_SEQUENCE = "FareElementInSequence"
    FARE_STRUCTURE_ELEMENT_IN_SEQUENCE = "FareStructureElementInSequence"
