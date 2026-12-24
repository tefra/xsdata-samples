from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class EntityNamePartQualifier(StrEnum):
    """
    vocSet: T15888 (C-0-T15888-cpt).
    """

    LS = "LS"
    AC = "AC"
    NB = "NB"
    PR = "PR"
    VV = "VV"
    AD = "AD"
    BR = "BR"
    SP = "SP"
    CL = "CL"
    IN = "IN"
    TITLE = "TITLE"
