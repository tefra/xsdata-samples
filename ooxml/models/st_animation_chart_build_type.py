from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


class StAnimationChartBuildType(StrEnum):
    ALL_AT_ONCE = "allAtOnce"
    SERIES = "series"
    CATEGORY = "category"
    SERIES_EL = "seriesEl"
    CATEGORY_EL = "categoryEl"
