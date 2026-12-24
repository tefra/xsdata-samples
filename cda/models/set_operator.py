from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class SetOperator(StrEnum):
    """
    vocSet: D17416 (C-0-D17416-cpt).
    """

    A = "A"
    E = "E"
    H = "H"
    I = "I"
    P = "P"
