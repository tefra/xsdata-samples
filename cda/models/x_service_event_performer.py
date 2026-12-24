from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XServiceEventPerformer(StrEnum):
    """
    abstDomain: V19606 (C-0-D10901-V19606-cpt).
    """

    PRF = "PRF"
    PPRF = "PPRF"
    SPRF = "SPRF"
