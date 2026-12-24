from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ActClassSupply(StrEnum):
    """
    specDomain: S11535 (C-0-T11527-S13856-S11535-cpt).
    """

    SPLY = "SPLY"
    DIET = "DIET"
