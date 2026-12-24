from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class CalendarCycleOneLetter(StrEnum):
    """
    abstDomain: V10701 (C-0-D10684-V10701-cpt).
    """

    D = "D"
    H = "H"
    J = "J"
    M = "M"
    N = "N"
    S = "S"
    W = "W"
    Y = "Y"
