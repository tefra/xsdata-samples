from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StShowDataAs(StrEnum):
    NORMAL = "normal"
    DIFFERENCE = "difference"
    PERCENT = "percent"
    PERCENT_DIFF = "percentDiff"
    RUN_TOTAL = "runTotal"
    PERCENT_OF_ROW = "percentOfRow"
    PERCENT_OF_COL = "percentOfCol"
    PERCENT_OF_TOTAL = "percentOfTotal"
    INDEX = "index"
