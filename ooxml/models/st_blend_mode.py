from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


class StBlendMode(StrEnum):
    OVER = "over"
    MULT = "mult"
    SCREEN = "screen"
    DARKEN = "darken"
    LIGHTEN = "lighten"
