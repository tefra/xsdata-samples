from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


class StSecondaryChildAlignment(StrEnum):
    NONE = "none"
    T = "t"
    B = "b"
    L = "l"
    R = "r"
