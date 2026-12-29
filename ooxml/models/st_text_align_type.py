from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


class StTextAlignType(StrEnum):
    L = "l"
    CTR = "ctr"
    R = "r"
    JUST = "just"
    JUST_LOW = "justLow"
    DIST = "dist"
    THAI_DIST = "thaiDist"
