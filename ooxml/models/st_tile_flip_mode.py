from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


class StTileFlipMode(StrEnum):
    NONE = "none"
    X = "x"
    Y = "y"
    XY = "xy"
