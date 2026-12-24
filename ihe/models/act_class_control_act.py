from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ActClassControlAct(StrEnum):
    """
    specDomain: S11534 (C-0-T11527-S13856-S11534-cpt).
    """

    CACT = "CACT"
    ACTN = "ACTN"
    INFO = "INFO"
    STC = "STC"
