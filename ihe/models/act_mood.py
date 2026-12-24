from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ActMood(StrEnum):
    """
    vocSet: T10196 (C-0-T10196-cpt).
    """

    PRP = "PRP"
    RMD = "RMD"
    INT = "INT"
    APT = "APT"
    ARQ = "ARQ"
    PRMS = "PRMS"
    RQO = "RQO"
    SLOT = "SLOT"
    DEF = "DEF"
    EVN = "EVN"
    CRT = "CRT"
    EVN_CRT = "EVN.CRT"
    GOL = "GOL"
    EXPEC = "EXPEC"
    OPT = "OPT"
    PERM = "PERM"
    PERMRQ = "PERMRQ"
    RSK = "RSK"
