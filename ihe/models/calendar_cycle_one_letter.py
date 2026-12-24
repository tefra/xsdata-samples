from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class CalendarCycleOneLetter(StrEnum):
    """
    abstDomain: A10701 (C-0-T10684-A10701-cpt).
    """

    D = "D"
    J = "J"
    H = "H"
    N = "N"
    M = "M"
    S = "S"
    W = "W"
    Y = "Y"
