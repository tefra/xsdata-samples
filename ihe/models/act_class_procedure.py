from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ActClassProcedure(StrEnum):
    """
    specDomain: S11532 (C-0-T11527-S13856-S11532-cpt).
    """

    PROC = "PROC"
    SPECCOLLECT = "SPECCOLLECT"
