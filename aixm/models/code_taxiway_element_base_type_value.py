from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeTaxiwayElementBaseTypeValue(StrEnum):
    NORMAL = "NORMAL"
    INTERSECTION = "INTERSECTION"
    SHOULDER = "SHOULDER"
    HOLDING_BAY = "HOLDING_BAY"
