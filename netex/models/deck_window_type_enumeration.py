from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class DeckWindowTypeEnumeration(StrEnum):
    INTERSPACED = "interspaced"
    CONTINUOUS = "continuous"
    PANORAMA = "panorama"
    PORTHOLE = "porthole"
    OTHER = "other"
