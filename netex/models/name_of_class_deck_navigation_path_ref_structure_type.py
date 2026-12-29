from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassDeckNavigationPathRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    DeckNavigationPath.
    """

    DECK_NAVIGATION_PATH = "DeckNavigationPath"
