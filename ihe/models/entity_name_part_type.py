from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class EntityNamePartType(StrEnum):
    """
    vocSet: T15880 (C-0-T15880-cpt).
    """

    DEL = "DEL"
    PFX = "PFX"
    SFX = "SFX"
    FAM = "FAM"
    GIV = "GIV"
