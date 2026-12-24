from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class RoleClassPassive(StrEnum):
    """
    abstDomain: A19105 (C-0-T11555-S13940-A19313-A19105-cpt).
    """

    DST = "DST"
    RET = "RET"
    MANU = "MANU"
    THER = "THER"
    SDLOC = "SDLOC"
    DSDLOC = "DSDLOC"
    ISDLOC = "ISDLOC"
    ADMM = "ADMM"
    ACCESS = "ACCESS"
    BIRTHPL = "BIRTHPL"
    EXPR = "EXPR"
    HLTHCHRT = "HLTHCHRT"
    HLD = "HLD"
    IDENT = "IDENT"
    MNT = "MNT"
    OWN = "OWN"
    DEATHPLC = "DEATHPLC"
    RGPR = "RGPR"
    TERR = "TERR"
    WRTE = "WRTE"
