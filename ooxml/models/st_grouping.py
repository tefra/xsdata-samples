from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


class StGrouping(StrEnum):
    PERCENT_STACKED = "percentStacked"
    STANDARD = "standard"
    STACKED = "stacked"
