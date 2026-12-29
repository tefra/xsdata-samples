from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


class StDlblPos(StrEnum):
    BEST_FIT = "bestFit"
    B = "b"
    CTR = "ctr"
    IN_BASE = "inBase"
    IN_END = "inEnd"
    L = "l"
    OUT_END = "outEnd"
    R = "r"
    T = "t"
