from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeLevelTableDesignatorBaseTypeValue(StrEnum):
    IFR = "IFR"
    IFR_METRES = "IFR_METRES"
    VFR = "VFR"
    VFR_METRES = "VFR_METRES"
    IFR_RVSM = "IFR_RVSM"
    IFR_METRES_RVSM = "IFR_METRES_RVSM"
    VFR_RVSM = "VFR_RVSM"
    VFR_METRES_RVSM = "VFR_METRES_RVSM"
