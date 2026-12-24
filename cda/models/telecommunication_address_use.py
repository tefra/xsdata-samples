from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class TelecommunicationAddressUse(StrEnum):
    """
    vocSet: D201 (C-0-D201-cpt).
    """

    H = "H"
    HP = "HP"
    HV = "HV"
    WP = "WP"
    DIR = "DIR"
    PUB = "PUB"
    BAD = "BAD"
    TMP = "TMP"
    AS = "AS"
    EC = "EC"
    MC = "MC"
    PG = "PG"
