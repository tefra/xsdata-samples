from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class EntityNameUse(StrEnum):
    """
    vocSet: T15913 (C-0-T15913-cpt).
    """

    SRCH = "SRCH"
    SNDX = "SNDX"
    PHON = "PHON"
    L = "L"
    OR = "OR"
    ABC = "ABC"
    IDE = "IDE"
    SYL = "SYL"
    C = "C"
    P = "P"
    A = "A"
    I = "I"
    R = "R"
    ASGN = "ASGN"
