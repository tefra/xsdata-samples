from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeAirspaceAggregationBaseTypeValue(StrEnum):
    BASE = "BASE"
    UNION = "UNION"
    INTERS = "INTERS"
    SUBTR = "SUBTR"
