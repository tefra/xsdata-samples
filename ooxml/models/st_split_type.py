from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


class StSplitType(StrEnum):
    AUTO = "auto"
    CUST = "cust"
    PERCENT = "percent"
    POS = "pos"
    VAL = "val"
