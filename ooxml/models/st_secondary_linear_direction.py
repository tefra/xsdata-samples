from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


class StSecondaryLinearDirection(StrEnum):
    NONE = "none"
    FROM_L = "fromL"
    FROM_R = "fromR"
    FROM_T = "fromT"
    FROM_B = "fromB"
