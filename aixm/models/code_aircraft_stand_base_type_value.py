from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeAircraftStandBaseTypeValue(StrEnum):
    NI = "NI"
    ANG_NI = "ANG_NI"
    ANG_NO = "ANG_NO"
    PARL = "PARL"
    RMT = "RMT"
    ISOL = "ISOL"
