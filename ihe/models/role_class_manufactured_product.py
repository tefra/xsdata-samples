from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class RoleClassManufacturedProduct(StrEnum):
    """
    specDomain: S11580 (C-0-T11555-S13940-A19313-A19105-S11580-cpt).
    """

    MANU = "MANU"
    THER = "THER"
