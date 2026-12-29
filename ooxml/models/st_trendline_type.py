from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


class StTrendlineType(StrEnum):
    EXP = "exp"
    LINEAR = "linear"
    LOG = "log"
    MOVING_AVG = "movingAvg"
    POLY = "poly"
    POWER = "power"
