from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeApronElementBaseTypeValue(StrEnum):
    NORMAL = "NORMAL"
    PARKING = "PARKING"
    RAMP = "RAMP"
    CARGO = "CARGO"
    FUEL = "FUEL"
    HARDSTAND = "HARDSTAND"
    MAINT = "MAINT"
    MILITARY = "MILITARY"
    LOADING = "LOADING"
    TAXILANE = "TAXILANE"
    TURNAROUND = "TURNAROUND"
    TEMPORARY = "TEMPORARY"
    STAIRS = "STAIRS"
