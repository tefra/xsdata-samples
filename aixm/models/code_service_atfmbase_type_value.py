from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeServiceAtfmbaseTypeValue(StrEnum):
    FPL = "FPL"
    FPLV = "FPLV"
    ATFM = "ATFM"
    CLEARANCE = "CLEARANCE"
    SCHED = "SCHED"
