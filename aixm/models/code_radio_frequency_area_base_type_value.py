from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeRadioFrequencyAreaBaseTypeValue(StrEnum):
    COV = "COV"
    T_COV = "T_COV"
    SCL = "SCL"
    RHG = "RHG"
    UNREL = "UNREL"
    RES = "RES"
    UUS = "UUS"
    OUT = "OUT"
    ESV = "ESV"
