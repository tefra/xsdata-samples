from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:schemas-microsoft-com:office:word"


class StWrapType(StrEnum):
    TOP_AND_BOTTOM = "topAndBottom"
    SQUARE = "square"
    NONE = "none"
    TIGHT = "tight"
    THROUGH = "through"
