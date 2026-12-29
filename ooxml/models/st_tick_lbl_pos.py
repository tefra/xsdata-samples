from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


class StTickLblPos(StrEnum):
    HIGH = "high"
    LOW = "low"
    NEXT_TO = "nextTo"
    NONE = "none"
