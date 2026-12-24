from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ActMoodCompletionTrack(StrEnum):
    """
    abstDomain: A10197 (C-0-T10196-A10197-cpt).
    """

    PRP = "PRP"
    RMD = "RMD"
    INT = "INT"
    APT = "APT"
    ARQ = "ARQ"
    PRMS = "PRMS"
    RQO = "RQO"
    SLOT = "SLOT"
    DEF = "DEF"
    EVN = "EVN"
