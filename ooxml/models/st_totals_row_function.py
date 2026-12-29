from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StTotalsRowFunction(StrEnum):
    NONE = "none"
    SUM = "sum"
    MIN = "min"
    MAX = "max"
    AVERAGE = "average"
    COUNT = "count"
    COUNT_NUMS = "countNums"
    STD_DEV = "stdDev"
    VAR = "var"
    CUSTOM = "custom"
