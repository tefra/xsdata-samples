from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class RoleClassPartitivePartByBot(StrEnum):
    """
    specDomain: S19102 (C-0-T11555-S13940-A10429-S19102-cpt).
    """

    PART = "PART"
    ACTM = "ACTM"
