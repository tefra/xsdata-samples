from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class NullFlavor(StrEnum):
    """
    vocSet: T10609 (C-0-T10609-cpt).
    """

    OTH = "OTH"
    NINF = "NINF"
    PINF = "PINF"
    ASKU = "ASKU"
    NAV = "NAV"
    UNK = "UNK"
    QS = "QS"
    NASK = "NASK"
    TRC = "TRC"
    NI = "NI"
    MSK = "MSK"
    NA = "NA"
    UNC = "UNC"
