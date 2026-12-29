from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


class StErrValType(StrEnum):
    CUST = "cust"
    FIXED_VAL = "fixedVal"
    PERCENTAGE = "percentage"
    STD_DEV = "stdDev"
    STD_ERR = "stdErr"
