from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class RoleClassManufacturedProduct(StrEnum):
    """
    specDomain: V11580 (C-0-D11555-V13940-V19313-V19105-V11580-cpt).
    """

    MANU = "MANU"
    THER = "THER"
