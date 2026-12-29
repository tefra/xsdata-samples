from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


class StPathFillMode(StrEnum):
    NONE = "none"
    NORM = "norm"
    LIGHTEN = "lighten"
    LIGHTEN_LESS = "lightenLess"
    DARKEN = "darken"
    DARKEN_LESS = "darkenLess"
