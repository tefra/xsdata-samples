from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class EntityNamePartType(StrEnum):
    """
    vocSet: D15880 (C-0-D15880-cpt).
    """

    DEL = "DEL"
    PFX = "PFX"
    SFX = "SFX"
    FAM = "FAM"
    GIV = "GIV"
