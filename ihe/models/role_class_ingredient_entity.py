from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class RoleClassIngredientEntity(StrEnum):
    """
    specDomain: S10430 (C-0-T11555-S13940-A10429-S10430-cpt).
    """

    IACT = "IACT"
    COLR = "COLR"
    FLVR = "FLVR"
    PRSV = "PRSV"
    STBL = "STBL"
    ACTI = "ACTI"
    ACTIB = "ACTIB"
    ACTIM = "ACTIM"
    ACTIR = "ACTIR"
    INGR = "INGR"
    ADTV = "ADTV"
    BASE = "BASE"
