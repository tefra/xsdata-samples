from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


class StTextAnchoringType(StrEnum):
    T = "t"
    CTR = "ctr"
    B = "b"
    JUST = "just"
    DIST = "dist"
