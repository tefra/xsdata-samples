from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ActRelationshipReason(StrEnum):
    """
    specDomain: S10321 (C-0-T10317-A18977-S10321-cpt).
    """

    MITGT = "MITGT"
    RCVY = "RCVY"
    RSON = "RSON"
    BLOCK = "BLOCK"
    CURE_ADJ = "CURE.ADJ"
    MTGT_ADJ = "MTGT.ADJ"
    CURE = "CURE"
    DIAG = "DIAG"
    SYMP = "SYMP"
