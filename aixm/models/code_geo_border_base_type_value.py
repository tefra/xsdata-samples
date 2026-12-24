from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeGeoBorderBaseTypeValue(StrEnum):
    STATE = "STATE"
    WATER = "WATER"
    COAST = "COAST"
    RIVER = "RIVER"
    BANK = "BANK"
