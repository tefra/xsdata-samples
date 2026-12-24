from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeGuidanceLineBaseTypeValue(StrEnum):
    RWY = "RWY"
    TWY = "TWY"
    APRON = "APRON"
    GATE_TLANE = "GATE_TLANE"
    LI_TLANE = "LI_TLANE"
    LO_TLANE = "LO_TLANE"
    AIR_TLANE = "AIR_TLANE"
