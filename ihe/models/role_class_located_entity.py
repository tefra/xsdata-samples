from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class RoleClassLocatedEntity(StrEnum):
    """
    specDomain: S16815 (C-0-T11555-S13940-A10429-S16815-cpt).
    """

    LOCE = "LOCE"
    STOR = "STOR"
