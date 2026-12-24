from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ActMoodIntent(StrEnum):
    """
    specDomain: S10199 (C-0-T10196-A10197-S10199-cpt).
    """

    PRP = "PRP"
    RMD = "RMD"
    INT = "INT"
    APT = "APT"
    ARQ = "ARQ"
    PRMS = "PRMS"
    RQO = "RQO"
    SLOT = "SLOT"
