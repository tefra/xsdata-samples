from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


class StLightRigDirection(StrEnum):
    TL = "tl"
    T = "t"
    TR = "tr"
    L = "l"
    R = "r"
    BL = "bl"
    B = "b"
    BR = "br"
