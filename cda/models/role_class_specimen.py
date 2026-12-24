from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class RoleClassSpecimen(StrEnum):
    """
    specDomain: V11591 (C-0-D11555-V13940-V10429-V11591-cpt).
    """

    SPEC = "SPEC"
    ALQT = "ALQT"
    ISLT = "ISLT"
