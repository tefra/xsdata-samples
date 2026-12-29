from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
)


class StAlignH(StrEnum):
    LEFT = "left"
    RIGHT = "right"
    CENTER = "center"
    INSIDE = "inside"
    OUTSIDE = "outside"
