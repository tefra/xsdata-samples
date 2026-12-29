from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassDeckPathLinkRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    DeckPathLink.
    """

    DECK_PATH_LINK = "DeckPathLink"
