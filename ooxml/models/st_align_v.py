from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
)


class StAlignV(StrEnum):
    TOP = "top"
    BOTTOM = "bottom"
    CENTER = "center"
    INSIDE = "inside"
    OUTSIDE = "outside"
