from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeNitrogenBaseTypeValue(StrEnum):
    LPNG = "LPNG"
    HPNG = "HPNG"
    LHNG = "LHNG"
    LNG = "LNG"
    NGRB = "NGRB"
    HNGRB = "HNGRB"
    LNGRB = "LNGRB"
    NG = "NG"
