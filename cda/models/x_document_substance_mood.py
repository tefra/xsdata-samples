from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XDocumentSubstanceMood(StrEnum):
    """
    abstDomain: V19461 (C-0-D10196-V19461-cpt).
    """

    INT = "INT"
    EVN = "EVN"
    PRMS = "PRMS"
    PRP = "PRP"
    RQO = "RQO"
