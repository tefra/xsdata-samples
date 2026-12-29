from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


class StChartBuildStep(StrEnum):
    CATEGORY = "category"
    PT_IN_CATEGORY = "ptInCategory"
    SERIES = "series"
    PT_IN_SERIES = "ptInSeries"
    ALL_PTS = "allPts"
    GRID_LEGEND = "gridLegend"
