from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class RoleClassLicensedEntity(StrEnum):
    """
    specDomain: S16773 (C-0-T11555-S13940-A19313-A19316-A10416-S16773-cpt).
    """

    LIC = "LIC"
    PROV = "PROV"
    NOT = "NOT"
