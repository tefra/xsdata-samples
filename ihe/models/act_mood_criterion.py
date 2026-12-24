from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ActMoodCriterion(StrEnum):
    """
    specDomain: S22042 (C-0-T10196-A10202-S22042-cpt).
    """

    CRT = "CRT"
    EVN_CRT = "EVN.CRT"
