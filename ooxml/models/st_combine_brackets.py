from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class StCombineBrackets(StrEnum):
    NONE = "none"
    ROUND = "round"
    SQUARE = "square"
    ANGLE = "angle"
    CURLY = "curly"
