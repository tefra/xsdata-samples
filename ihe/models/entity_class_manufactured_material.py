from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class EntityClassManufacturedMaterial(StrEnum):
    """
    specDomain: S13934 (C-0-T10882-S13922-S10883-S13934-cpt).
    """

    CONT = "CONT"
    HOLD = "HOLD"
    DEV = "DEV"
    CER = "CER"
    MODDV = "MODDV"
    MMAT = "MMAT"
