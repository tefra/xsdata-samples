from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XActRelationshipPertinentInfo(StrEnum):
    """
    abstDomain: A19562 (C-0-T10317-A19562-cpt).
    """

    SUBJ = "SUBJ"
    SPRT = "SPRT"
    CAUS = "CAUS"
    MFST = "MFST"
    REFR = "REFR"
