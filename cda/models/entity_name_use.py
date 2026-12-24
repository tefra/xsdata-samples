from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class EntityNameUse(StrEnum):
    """
    vocSet: D15913 (C-0-D15913-cpt).
    """

    SRCH = "SRCH"
    PHON = "PHON"
    SNDX = "SNDX"
    ABC = "ABC"
    IDE = "IDE"
    SYL = "SYL"
    C = "C"
    L = "L"
    P = "P"
    A = "A"
    ASGN = "ASGN"
    I = "I"
    R = "R"
