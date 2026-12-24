from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class RoleClassEmployee(StrEnum):
    """
    specDomain: S11569 (C-0-T11555-S13940-A19313-A19316-A10416-S11569-cpt).
    """

    EMP = "EMP"
    MIL = "MIL"
