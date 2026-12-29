from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
)


class StWrapText(StrEnum):
    BOTH_SIDES = "bothSides"
    LEFT = "left"
    RIGHT = "right"
    LARGEST = "largest"
