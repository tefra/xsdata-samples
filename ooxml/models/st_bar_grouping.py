from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


class StBarGrouping(StrEnum):
    PERCENT_STACKED = "percentStacked"
    CLUSTERED = "clustered"
    STANDARD = "standard"
    STACKED = "stacked"
