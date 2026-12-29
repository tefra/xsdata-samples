from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


class StCrosses(StrEnum):
    AUTO_ZERO = "autoZero"
    MAX = "max"
    MIN = "min"
