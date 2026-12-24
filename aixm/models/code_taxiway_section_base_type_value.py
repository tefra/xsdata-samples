from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeTaxiwaySectionBaseTypeValue(StrEnum):
    CL = "CL"
    EDGE = "EDGE"
    END = "END"
    RWY_INT = "RWY_INT"
    TWY_INT = "TWY_INT"
