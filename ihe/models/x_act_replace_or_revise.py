from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XActReplaceOrRevise(StrEnum):
    """
    abstDomain: A19764 (C-0-T10317-A19764-cpt).
    """

    MOD = "MOD"
    RPLC = "RPLC"
