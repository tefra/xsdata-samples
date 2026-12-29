from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


class StScatterStyle(StrEnum):
    NONE = "none"
    LINE = "line"
    LINE_MARKER = "lineMarker"
    MARKER = "marker"
    SMOOTH = "smooth"
    SMOOTH_MARKER = "smoothMarker"
