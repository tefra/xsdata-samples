from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


class StTloleChartBuildType(StrEnum):
    ALL_AT_ONCE = "allAtOnce"
    SERIES = "series"
    CATEGORY = "category"
    SERIES_EL = "seriesEl"
    CATEGORY_EL = "categoryEl"
