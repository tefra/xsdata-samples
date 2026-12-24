from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XRoleClassCoverage(StrEnum):
    """
    abstDomain: A14008 (C-0-T11555-A14008-cpt).
    """

    SPNSR = "SPNSR"
    COVPTY = "COVPTY"
    POLHOLD = "POLHOLD"
    UNDWRT = "UNDWRT"
