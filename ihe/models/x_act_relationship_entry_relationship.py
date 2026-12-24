from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XActRelationshipEntryRelationship(StrEnum):
    """
    abstDomain: A19447 (C-0-T10317-A19447-cpt).
    """

    XCRPT = "XCRPT"
    GEVL = "GEVL"
    COMP = "COMP"
    RSON = "RSON"
    SUBJ = "SUBJ"
    SPRT = "SPRT"
    CAUS = "CAUS"
    MFST = "MFST"
    REFR = "REFR"
    SAS = "SAS"
