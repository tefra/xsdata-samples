from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class EntityClassDevice(StrEnum):
    """
    specDomain: V11623 (C-0-D10882-V13922-V10883-V13934-V11623-cpt).
    """

    DEV = "DEV"
    CER = "CER"
    MODDV = "MODDV"
