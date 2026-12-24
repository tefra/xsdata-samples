from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XActRelationshipExternalReference(StrEnum):
    """
    abstDomain: A19000 (C-0-T10317-A19000-cpt).
    """

    XCRPT = "XCRPT"
    ELNK = "ELNK"
    SUBJ = "SUBJ"
    SPRT = "SPRT"
    REFR = "REFR"
    RPLC = "RPLC"
