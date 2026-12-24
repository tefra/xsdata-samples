from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeProcedureDistanceBaseTypeValue(StrEnum):
    HAT = "HAT"
    OM = "OM"
    MM = "MM"
    IM = "IM"
    PFAF = "PFAF"
    GSANT = "GSANT"
    FAF = "FAF"
    MAP = "MAP"
    THLD = "THLD"
    VDP = "VDP"
    RECH = "RECH"
