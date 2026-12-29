from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


class StTlchartSubelementType(StrEnum):
    GRID_LEGEND = "gridLegend"
    SERIES = "series"
    CATEGORY = "category"
    PT_IN_SERIES = "ptInSeries"
    PT_IN_CATEGORY = "ptInCategory"
