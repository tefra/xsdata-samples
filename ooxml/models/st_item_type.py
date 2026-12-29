from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StItemType(StrEnum):
    DATA = "data"
    DEFAULT = "default"
    SUM = "sum"
    COUNT_A = "countA"
    AVG = "avg"
    MAX = "max"
    MIN = "min"
    PRODUCT = "product"
    COUNT = "count"
    STD_DEV = "stdDev"
    STD_DEV_P = "stdDevP"
    VAR = "var"
    VAR_P = "varP"
    GRAND = "grand"
    BLANK = "blank"
