from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ProbabilityDistributionType(StrEnum):
    """
    vocSet: D10747 (C-0-D10747-cpt).
    """

    B = "B"
    E = "E"
    F = "F"
    G = "G"
    LN = "LN"
    N = "N"
    T = "T"
    U = "U"
    X2 = "X2"
