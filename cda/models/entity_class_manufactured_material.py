from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class EntityClassManufacturedMaterial(StrEnum):
    """
    specDomain: V13934 (C-0-D10882-V13922-V10883-V13934-cpt).
    """

    CONT = "CONT"
    HOLD = "HOLD"
    DEV = "DEV"
    CER = "CER"
    MODDV = "MODDV"
    MMAT = "MMAT"
