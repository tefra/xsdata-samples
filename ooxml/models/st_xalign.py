from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/sharedTypes"
)


class StXalign(StrEnum):
    LEFT = "left"
    CENTER = "center"
    RIGHT = "right"
    INSIDE = "inside"
    OUTSIDE = "outside"
