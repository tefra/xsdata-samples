from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeProcedureFixRoleBaseTypeValue(StrEnum):
    FAF = "FAF"
    FPAP = "FPAP"
    FROP = "FROP"
    FTP = "FTP"
    IAF = "IAF"
    IF = "IF"
    IF_IAF = "IF_IAF"
    LTP = "LTP"
    MAHF = "MAHF"
    MAPT = "MAPT"
    SDF = "SDF"
    TP = "TP"
    VDP = "VDP"
