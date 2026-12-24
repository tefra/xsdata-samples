from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class RoleClassAssignedEntity(StrEnum):
    """
    specDomain: S11595
    (C-0-T11555-S13940-A19313-A19316-A10416-S14006-S11595-cpt).
    """

    CON = "CON"
    ECON = "ECON"
    NOK = "NOK"
    ASSIGNED = "ASSIGNED"
    COMPAR = "COMPAR"
    SGNOFF = "SGNOFF"
