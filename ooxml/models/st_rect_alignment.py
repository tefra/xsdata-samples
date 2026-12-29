from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


class StRectAlignment(StrEnum):
    TL = "tl"
    T = "t"
    TR = "tr"
    L = "l"
    CTR = "ctr"
    R = "r"
    BL = "bl"
    B = "b"
    BR = "br"
