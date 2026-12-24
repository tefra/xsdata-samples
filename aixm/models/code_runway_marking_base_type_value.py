from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeRunwayMarkingBaseTypeValue(StrEnum):
    PRECISION = "PRECISION"
    NONPRECISION = "NONPRECISION"
    BASIC = "BASIC"
    NONE = "NONE"
    RUNWAY_NUMBERS = "RUNWAY_NUMBERS"
    NON_STANDARD = "NON_STANDARD"
    HELIPORT = "HELIPORT"
