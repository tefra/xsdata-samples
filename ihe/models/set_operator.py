from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class SetOperator(StrEnum):
    """
    vocSet: T17416 (C-0-T17416-cpt).
    """

    VALUE_SET_OPERATOR = "_ValueSetOperator"
    H = "H"
    E = "E"
    I = "I"
    A = "A"
    P = "P"
