from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeLocationQualifierBaseTypeValue(StrEnum):
    DEP = "DEP"
    XNG = "XNG"
    ARR = "ARR"
    ACT = "ACT"
    AVBL = "AVBL"
