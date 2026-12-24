from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class RoleClassDistributedMaterial(StrEnum):
    """
    specDomain: S10418 (C-0-T11555-S13940-A19313-A19105-S10418-cpt).
    """

    DST = "DST"
    RET = "RET"
