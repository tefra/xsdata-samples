from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StCfvoType(StrEnum):
    NUM = "num"
    PERCENT = "percent"
    MAX = "max"
    MIN = "min"
    FORMULA = "formula"
    PERCENTILE = "percentile"
