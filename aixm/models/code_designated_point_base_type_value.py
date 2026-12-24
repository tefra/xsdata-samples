from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeDesignatedPointBaseTypeValue(StrEnum):
    ICAO = "ICAO"
    COORD = "COORD"
    CNF = "CNF"
    DESIGNED = "DESIGNED"
    MTR = "MTR"
    TERMINAL = "TERMINAL"
    BRG_DIST = "BRG_DIST"
