from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeRunwayProtectionAreaBaseTypeValue(StrEnum):
    CWY = "CWY"
    RESA = "RESA"
    OFZ = "OFZ"
    IOFZ = "IOFZ"
    POFZ = "POFZ"
    ILS = "ILS"
    VGSI = "VGSI"
    STOPWAY = "STOPWAY"
