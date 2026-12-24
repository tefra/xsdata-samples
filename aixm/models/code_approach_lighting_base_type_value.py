from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeApproachLightingBaseTypeValue(StrEnum):
    ALSAF = "ALSAF"
    MALS = "MALS"
    MALSR = "MALSR"
    SALS = "SALS"
    SSALS = "SSALS"
    SSALR = "SSALR"
    LDIN = "LDIN"
    ODALS = "ODALS"
    AFOVRN = "AFOVRN"
    MILOVRN = "MILOVRN"
    CALVERT = "CALVERT"
