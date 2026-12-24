from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ActClassPosition(StrEnum):
    """
    specDomain: S21646 (C-0-T11527-S13856-S11529-S21646-cpt).
    """

    POS = "POS"
    POSACC = "POSACC"
    POSCOORD = "POSCOORD"
