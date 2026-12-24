from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class EntityClassDevice(StrEnum):
    """
    specDomain: S11623 (C-0-T10882-S13922-S10883-S13934-S11623-cpt).
    """

    DEV = "DEV"
    CER = "CER"
    MODDV = "MODDV"
