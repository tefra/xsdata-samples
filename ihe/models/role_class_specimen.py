from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class RoleClassSpecimen(StrEnum):
    """
    specDomain: S11591 (C-0-T11555-S13940-A10429-S11591-cpt).
    """

    SPEC = "SPEC"
    ALQT = "ALQT"
    ISLT = "ISLT"
