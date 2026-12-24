from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XSuccReplPrev(StrEnum):
    """
    abstDomain: A19753 (C-0-T10317-A19753-cpt).
    """

    PREV = "PREV"
    RPLC = "RPLC"
    SUCC = "SUCC"
