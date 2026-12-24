from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ActClassContract(StrEnum):
    """
    specDomain: S14002 (C-0-T11527-S13856-S14002-cpt).
    """

    FCNTRCT = "FCNTRCT"
    COV = "COV"
    CNTRCT = "CNTRCT"
