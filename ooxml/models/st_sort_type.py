from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StSortType(StrEnum):
    NONE = "none"
    ASCENDING = "ascending"
    DESCENDING = "descending"
    ASCENDING_ALPHA = "ascendingAlpha"
    DESCENDING_ALPHA = "descendingAlpha"
    ASCENDING_NATURAL = "ascendingNatural"
    DESCENDING_NATURAL = "descendingNatural"
