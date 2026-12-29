from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassPlaceInSequenceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    PlaceInSequence.
    """

    PLACE_IN_SEQUENCE = "PlaceInSequence"
