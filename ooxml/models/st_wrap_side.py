from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:schemas-microsoft-com:office:word"


class StWrapSide(StrEnum):
    BOTH = "both"
    LEFT = "left"
    RIGHT = "right"
    LARGEST = "largest"
