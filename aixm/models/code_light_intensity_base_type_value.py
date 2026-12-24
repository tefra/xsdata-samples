from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeLightIntensityBaseTypeValue(StrEnum):
    LIL = "LIL"
    LIM = "LIM"
    LIH = "LIH"
    LIL_LIH = "LIL_LIH"
    PREDETERMINED = "PREDETERMINED"
