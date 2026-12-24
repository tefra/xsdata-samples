from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ParticipationPhysicalPerformer(StrEnum):
    """
    specDomain: S10248 (C-0-T10901-S21573-S10248-cpt).
    """

    PRF = "PRF"
    DIST = "DIST"
    PPRF = "PPRF"
    SPRF = "SPRF"
