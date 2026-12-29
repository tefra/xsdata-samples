from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StWebSourceType(StrEnum):
    SHEET = "sheet"
    PRINT_AREA = "printArea"
    AUTO_FILTER = "autoFilter"
    RANGE = "range"
    CHART = "chart"
    PIVOT_TABLE = "pivotTable"
    QUERY = "query"
    LABEL = "label"
