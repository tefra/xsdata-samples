from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassDeckSpaceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    DeckSpace.
    """

    OTHER_DECK_SPACE = "OtherDeckSpace"
    PASSENGER_SPACE = "PassengerSpace"
