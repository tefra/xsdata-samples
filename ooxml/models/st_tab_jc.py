from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class StTabJc(StrEnum):
    CLEAR = "clear"
    START = "start"
    CENTER = "center"
    END = "end"
    DECIMAL = "decimal"
    BAR = "bar"
    NUM = "num"
    LEFT = "left"
    RIGHT = "right"
