from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XClinicalStatementEncounterMood(StrEnum):
    """
    abstDomain: A19648 (C-0-T10196-A19648-cpt).
    """

    APT = "APT"
    ARQ = "ARQ"
    EVN = "EVN"
    INT = "INT"
    PRMS = "PRMS"
    PRP = "PRP"
    RQO = "RQO"
