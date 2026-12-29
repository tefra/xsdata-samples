from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
)


class StRelFromH(StrEnum):
    MARGIN = "margin"
    PAGE = "page"
    COLUMN = "column"
    CHARACTER = "character"
    LEFT_MARGIN = "leftMargin"
    RIGHT_MARGIN = "rightMargin"
    INSIDE_MARGIN = "insideMargin"
    OUTSIDE_MARGIN = "outsideMargin"
