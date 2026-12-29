from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StDataConsolidateFunction(StrEnum):
    AVERAGE = "average"
    COUNT = "count"
    COUNT_NUMS = "countNums"
    MAX = "max"
    MIN = "min"
    PRODUCT = "product"
    STD_DEV = "stdDev"
    STD_DEVP = "stdDevp"
    SUM = "sum"
    VAR = "var"
    VARP = "varp"
