from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XActClassDocumentEntryAct(StrEnum):
    """
    abstDomain: V19604 (C-0-D11527-V13856-V19604-cpt).
    """

    ACT = "ACT"
    ACCM = "ACCM"
    CONS = "CONS"
    CTTEVENT = "CTTEVENT"
    INC = "INC"
    INFRM = "INFRM"
    PCPR = "PCPR"
    REG = "REG"
    SPCTRT = "SPCTRT"
