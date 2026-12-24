from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XClinicalStatementObservationMood(StrEnum):
    """
    abstDomain: A19644 (C-0-T10196-A19644-cpt).
    """

    GOL = "GOL"
    APT = "APT"
    ARQ = "ARQ"
    DEF = "DEF"
    EVN = "EVN"
    INT = "INT"
    PRMS = "PRMS"
    PRP = "PRP"
    RQO = "RQO"
