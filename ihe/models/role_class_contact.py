from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class RoleClassContact(StrEnum):
    """
    specDomain: S12205
    (C-0-T11555-S13940-A19313-A19316-A10416-S14006-S11595-S12205-cpt).
    """

    CON = "CON"
    ECON = "ECON"
    NOK = "NOK"
