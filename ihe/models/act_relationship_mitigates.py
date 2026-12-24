from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ActRelationshipMitigates(StrEnum):
    """
    specDomain: S19986 (C-0-T10317-A18977-S10321-S19986-cpt).
    """

    MITGT = "MITGT"
    RCVY = "RCVY"
