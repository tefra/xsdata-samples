from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


class StGrowDirection(StrEnum):
    T_L = "tL"
    T_R = "tR"
    B_L = "bL"
    B_R = "bR"
