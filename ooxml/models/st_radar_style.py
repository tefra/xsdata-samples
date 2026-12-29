from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


class StRadarStyle(StrEnum):
    STANDARD = "standard"
    MARKER = "marker"
    FILLED = "filled"
