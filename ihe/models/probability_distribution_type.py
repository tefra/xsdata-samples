from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ProbabilityDistributionType(StrEnum):
    """
    vocSet: T10747 (C-0-T10747-cpt).
    """

    G = "G"
    F = "F"
    T = "T"
    B = "B"
    X2 = "X2"
    E = "E"
    LN = "LN"
    N = "N"
    U = "U"
