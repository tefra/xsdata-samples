from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


class StMarkerStyle(StrEnum):
    CIRCLE = "circle"
    DASH = "dash"
    DIAMOND = "diamond"
    DOT = "dot"
    NONE = "none"
    PICTURE = "picture"
    PLUS = "plus"
    SQUARE = "square"
    STAR = "star"
    TRIANGLE = "triangle"
    X = "x"
    AUTO = "auto"
