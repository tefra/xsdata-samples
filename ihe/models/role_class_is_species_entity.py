from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class RoleClassIsSpeciesEntity(StrEnum):
    """
    specDomain: S10441 (C-0-T11555-S13940-A10428-S10441-cpt).
    """

    GEN = "GEN"
    GRIC = "GRIC"
