from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
)


class StRelFromV(StrEnum):
    MARGIN = "margin"
    PAGE = "page"
    PARAGRAPH = "paragraph"
    LINE = "line"
    TOP_MARGIN = "topMargin"
    BOTTOM_MARGIN = "bottomMargin"
    INSIDE_MARGIN = "insideMargin"
    OUTSIDE_MARGIN = "outsideMargin"
