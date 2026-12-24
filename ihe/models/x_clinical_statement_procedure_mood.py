from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XClinicalStatementProcedureMood(StrEnum):
    """
    abstDomain: A19647 (C-0-T10196-A19647-cpt).
    """

    APT = "APT"
    ARQ = "ARQ"
    DEF = "DEF"
    EVN = "EVN"
    INT = "INT"
    PRMS = "PRMS"
    PRP = "PRP"
    RQO = "RQO"
