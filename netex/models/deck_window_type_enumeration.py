from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class DeckWindowTypeEnumeration(StrEnum):
    """
    Allowed values for TYPE OF DECK WINDOW.

    Attributes:
        INTERSPACED: Window is interspaced by solid separators.
        CONTINUOUS: Window is interspaced by solid separators.
        PANORAMA: Window is a large panorama window.
        PORTHOLE: Window is a porthole shaped window.
        OTHER: Other type of Window.
    """

    INTERSPACED = "interspaced"
    CONTINUOUS = "continuous"
    PANORAMA = "panorama"
    PORTHOLE = "porthole"
    OTHER = "other"
