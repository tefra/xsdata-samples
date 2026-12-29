from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassDeckPlaceInSequenceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    DeckPlaceInSequence.
    """

    DECK_PLACE_IN_SEQUENCE = "DeckPlaceInSequence"
