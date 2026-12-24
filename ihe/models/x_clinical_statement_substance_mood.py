from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XClinicalStatementSubstanceMood(StrEnum):
    """
    abstDomain: A19645 (C-0-T10196-A19645-cpt).
    """

    EVN = "EVN"
    INT = "INT"
    PRMS = "PRMS"
    PRP = "PRP"
    RQO = "RQO"
