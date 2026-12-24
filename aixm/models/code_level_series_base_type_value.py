from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeLevelSeriesBaseTypeValue(StrEnum):
    ODD = "ODD"
    EVEN = "EVEN"
    ODD_HALF = "ODD_HALF"
    EVEN_HALF = "EVEN_HALF"
