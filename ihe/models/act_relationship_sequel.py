from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ActRelationshipSequel(StrEnum):
    """
    specDomain: S10337 (C-0-T10317-S10337-cpt).
    """

    XCRPT = "XCRPT"
    VRXCRPT = "VRXCRPT"
    FLFS = "FLFS"
    OCCR = "OCCR"
    OREF = "OREF"
    SCH = "SCH"
    SEQL = "SEQL"
    DOC = "DOC"
    GEVL = "GEVL"
    GEN = "GEN"
    OPTN = "OPTN"
    INST = "INST"
    APND = "APND"
    MTCH = "MTCH"
    MOD = "MOD"
    RCHAL = "RCHAL"
    RPLC = "RPLC"
    REV = "REV"
    SUCC = "SUCC"
    XFRM = "XFRM"
    UPDT = "UPDT"
