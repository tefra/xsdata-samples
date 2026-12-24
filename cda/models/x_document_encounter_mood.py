from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XDocumentEncounterMood(StrEnum):
    """
    abstDomain: V19459 (C-0-D10196-V19459-cpt).
    """

    INT = "INT"
    APT = "APT"
    ARQ = "ARQ"
    EVN = "EVN"
    PRMS = "PRMS"
    PRP = "PRP"
    RQO = "RQO"
