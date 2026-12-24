from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XClinicalStatementSupplyMood(StrEnum):
    """
    abstDomain: A19646 (C-0-T10196-A19646-cpt).
    """

    EVN = "EVN"
    INT = "INT"
