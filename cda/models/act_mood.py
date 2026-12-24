from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ActMood(StrEnum):
    """
    vocSet: D10196 (C-0-D10196-cpt).
    """

    INT = "INT"
    APT = "APT"
    ARQ = "ARQ"
    PRMS = "PRMS"
    PRP = "PRP"
    RQO = "RQO"
    SLOT = "SLOT"
    DEF = "DEF"
    EVN = "EVN"
    EVN_CRT = "EVN.CRT"
    GOL = "GOL"
    OPT = "OPT"
    PERM = "PERM"
    PERMRQ = "PERMRQ"
