from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class StRubyAlign(StrEnum):
    CENTER = "center"
    DISTRIBUTE_LETTER = "distributeLetter"
    DISTRIBUTE_SPACE = "distributeSpace"
    LEFT = "left"
    RIGHT = "right"
    RIGHT_VERTICAL = "rightVertical"
