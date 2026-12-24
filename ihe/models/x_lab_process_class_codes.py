from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XLabProcessClassCodes(StrEnum):
    """
    abstDomain: A19657 (C-0-T11527-A19657-cpt).
    """

    ACSN = "ACSN"
    CONTREG = "CONTREG"
    PROC = "PROC"
    SPCTRT = "SPCTRT"
    TRNS = "TRNS"
