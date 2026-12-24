from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class AddressPartType(StrEnum):
    """
    vocSet: T10642 (C-0-T10642-cpt).
    """

    ADL = "ADL"
    UNIT = "UNIT"
    UNID = "UNID"
    DAL = "DAL"
    DINSTA = "DINSTA"
    DINSTQ = "DINSTQ"
    DINST = "DINST"
    DMOD = "DMOD"
    DMODID = "DMODID"
    BNS = "BNS"
    POB = "POB"
    BNR = "BNR"
    BNN = "BNN"
    STR = "STR"
    STB = "STB"
    STTYP = "STTYP"
    SAL = "SAL"
    DIR = "DIR"
    CAR = "CAR"
    CEN = "CEN"
    CNT = "CNT"
    CPA = "CPA"
    DEL = "DEL"
    CTY = "CTY"
    ZIP = "ZIP"
    PRE = "PRE"
    STA = "STA"
